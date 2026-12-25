import os, sqlite3
from pathlib import Path

def connect():
    path=os.getenv("DATABASE_PATH","support_assistant.db")
    con=sqlite3.connect(path)
    con.row_factory=sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open', created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
        con.execute("""CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT, ticket_id INTEGER NOT NULL,
            role TEXT NOT NULL, content TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(ticket_id) REFERENCES tickets(id))""")
        con.execute("""CREATE TABLE IF NOT EXISTS approvals (
            id INTEGER PRIMARY KEY AUTOINCREMENT, ticket_id INTEGER NOT NULL,
            action TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")

def create_ticket(user, message):
    with connect() as con:
        cur=con.execute("INSERT INTO tickets(user) VALUES (?)",(user,))
        ticket_id=cur.lastrowid
        con.execute("INSERT INTO messages(ticket_id,role,content) VALUES (?,?,?)",(ticket_id,"user",message))
        return ticket_id

def add_message(ticket_id, role, content):
    with connect() as con:
        con.execute("INSERT INTO messages(ticket_id,role,content) VALUES (?,?,?)",(ticket_id,role,content))

def get_ticket(ticket_id):
    with connect() as con:
        ticket=con.execute("SELECT * FROM tickets WHERE id=?",(ticket_id,)).fetchone()
        if not ticket: return None
        messages=con.execute("SELECT role,content,created_at FROM messages WHERE ticket_id=? ORDER BY id",(ticket_id,)).fetchall()
        approvals=con.execute("SELECT id,action,status FROM approvals WHERE ticket_id=? ORDER BY id",(ticket_id,)).fetchall()
        return {"ticket":dict(ticket),"messages":[dict(x) for x in messages],"approvals":[dict(x) for x in approvals]}

def add_approval(ticket_id, action):
    with connect() as con:
        cur=con.execute("INSERT INTO approvals(ticket_id,action) VALUES (?,?)",(ticket_id,action))
        return cur.lastrowid
