CREATE TABLE conversations (id INTEGER PRIMARY KEY AUTOINCREMENT, session_id TEXT, role TEXT, content TEXT, tool_used TEXT, timestamp TEXT);
CREATE TABLE notes (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, content TEXT, tags TEXT, created_at TEXT, updated_at TEXT);
CREATE TABLE commands (id INTEGER PRIMARY KEY AUTOINCREMENT, raw_input TEXT, tool_used TEXT, parameters TEXT, success INTEGER, timestamp TEXT);
CREATE TABLE learned_workflows (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, trigger_phrases TEXT, steps TEXT, use_count INTEGER, created_at TEXT);
CREATE TABLE ssh_profiles (id INTEGER PRIMARY KEY AUTOINCREMENT, alias TEXT UNIQUE, hostname TEXT, username TEXT, port INTEGER, key_path TEXT, last_used TEXT, notes TEXT);
CREATE TABLE settings (key TEXT PRIMARY KEY, value TEXT, updated_at TEXT);
