import sqlite3, datetime, json
from app.bot.ui import ticket_ctrl
from khl import Channel

db_path = 'data/ticket_tool.db'

async def handle_create(bot, ev):
    guild_id = ev.body['guild_id']; user_id = ev.body['user_id']

    ch_data = await bot.client.gate.request('POST', 'channel/create', data={
        'guild_id': guild_id, 'name': f'ticket-{user_id[-4:]}', 'type': 1,
        'permission_overwrites': [{'user_id': user_id, 'allow': 2048}]})
    channel_id = ch_data['id']

    conn = sqlite3.connect(db_path); c = conn.cursor()
    c.execute('INSERT INTO tickets(guild_id,channel_id,owner_id,status,created_at) VALUES (?,?,?,?,?)',
              (guild_id, channel_id, user_id, 'OPEN', datetime.datetime.utcnow().isoformat()))
    conn.commit(); conn.close()

    await bot.client.gate.request('POST', 'message/create',
                                  data={'target_id': channel_id, 'type': 10,
                                        'content': json.dumps(ticket_ctrl(channel_id).build(), ensure_ascii=False)})

async def handle_close(bot, ev):
    channel_id = ev.body['value'].split('_')[1]
    await bot.client.gate.request('POST', 'message/create',
                                  data={'target_id': channel_id, 'type': 1, 'content': '🔒 工单已关闭（归档功能稍后补上）'})
    await bot.client.gate.request('POST', 'channel/update', data={'channel_id': channel_id, 'name': f'closed-{channel_id[-4:]}'})