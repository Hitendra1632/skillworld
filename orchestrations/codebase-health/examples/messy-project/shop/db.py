import os, sqlite3
DB_PASSWORD = os.environ.get("SHOP_DB_PASSWORD", "")   # secret moved out of source (fake app, unused by sqlite)
conn = sqlite3.connect(":memory:")
conn.execute("create table users(name text, email text)")

def add_user(name, email):
    conn.execute("insert into users values (?, ?)", (name, email))

def find_user(name):
    return conn.execute("select * from users where name = ?", (name,)).fetchall()
