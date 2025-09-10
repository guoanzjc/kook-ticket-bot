import json, logging, datetime
from khl import Bot, Message, Event, EventTypes
from app.bot.ui import ticket_panel
from app.bot.handler import handle_create, handle_close

with open('config.json') as f: config = json.load(f)
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s:%(name)s:%(message)s',
                    handlers=[logging.FileHandler(config['log_path'], encoding='utf-8')])
bot = Bot(token=config['bot_token'])

@bot.on_startup
async def startup(_): await bot.client.gate.request('POST', 'gateway/index', data={'compress': 0, 'interact': 1})

@bot.command(name='hello')
async def hello(msg: Message): await msg.reply('🎫 Ticket Tool 已启动！')

@bot.command(name='panel', prefixes=['', '/', '!'])
async def send_panel(msg: Message):
    logging.info(f'[PANEL] user={msg.author_id} channel={msg.ctx.channel.id}')
    await msg.reply(ticket_panel())

@bot.on_event('INTERACTION')
async def btn_click(b: Bot, e: Event):
    val = e.body['value']
    if val == 'create_ticket': await handle_create(b, e)
    elif val.startswith('close_'): await handle_close(b, e)

if __name__ == '__main__': bot.run()