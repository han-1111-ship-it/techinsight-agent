import json
import sqlite3
from datetime import datetime, timezone
from uuid import uuid4
from .config import settings

def now():
    return datetime.now(timezone.utc).isoformat()

def db():
    con = sqlite3.connect(settings.data_dir / 'app.db', timeout=30)
    con.row_factory = sqlite3.Row
    return con

def init():
    with db() as con:
        con.executescript('''
        CREATE TABLE IF NOT EXISTS documents (id TEXT PRIMARY KEY, filename TEXT, size INTEGER, status TEXT, chunks INTEGER, error TEXT, created_at TEXT);
        CREATE TABLE IF NOT EXISTS datasets (id TEXT PRIMARY KEY, filename TEXT, path TEXT, rows INTEGER, columns_json TEXT, created_at TEXT);
        CREATE TABLE IF NOT EXISTS conversations (id TEXT PRIMARY KEY, created_at TEXT);
        CREATE TABLE IF NOT EXISTS tasks (id TEXT PRIMARY KEY, conversation_id TEXT, question TEXT, dataset_id TEXT, status TEXT, result TEXT, trace TEXT, error TEXT, created_at TEXT, elapsed REAL);
        ''')

def ident(): return uuid4().hex
def rows(sql, args=()):
    with db() as con: return [dict(x) for x in con.execute(sql, args).fetchall()]
def execute(sql, args=()):
    with db() as con: con.execute(sql, args)

init()
