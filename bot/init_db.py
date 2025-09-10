import sqlite3, json, os
with open('config.json') as f: cfg = json.load(f)
db = cfg['sqlite_path']; os.makedirs(os.path.dirname(db), exist_ok=True)
conn = sqlite3.connect(db)
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS guild_settings (guild_id TEXT PRIMARY KEY, support_roles TEXT, observer_roles TEXT, auto_pin INTEGER DEFAULT 1, two_step_close INTEGER DEFAULT 1, rename_on_open TEXT, rename_on_close TEXT, welcome_message TEXT, close_message TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY AUTOINCREMENT, guild_id TEXT, channel_id TEXT, owner_id TEXT, status TEXT, created_at TEXT, closed_at TEXT, transcript_path TEXT)')
conn.commit(); conn.close(); print("✅ 数据库初始化完成")