"""Tidychair: type in tomorrow's appointments, get the reminder texts ready to copy."""
import hmac
import html
import json
import os
import re
import sqlite3
from base64 import b64encode
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

PAGE = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width"><title>Tidychair</title>
<h1>Tomorrow, {day}</h1>{rows}
<h2>Add an appointment</h2>
<form method="post" action="/add">
<label>Name <input name="name" required></label>
<label>Time <input name="time" type="time" required></label>
<label>Phone <input name="phone"></label>
<button>Add</button></form></html>"""


def reminder(name, time):
    return (f"Hi {name}, a reminder of your appointment tomorrow at {time}. "
            "Text me if you can't come.")


class Store:
    def __init__(self, path):
        self.path = path
        self._run("CREATE TABLE IF NOT EXISTS appt (day TEXT, time TEXT, name TEXT, phone TEXT)")

    def _run(self, sql, args=()):
        con = sqlite3.connect(self.path)
        con.row_factory = sqlite3.Row
        try:
            with con:
                return con.execute(sql, args).fetchall()
        finally:
            con.close()

    def add(self, day, time, name, phone):
        self._run("INSERT INTO appt VALUES (?, ?, ?, ?)", (day, time, name, phone))

    def for_day(self, day):
        return self._run("SELECT * FROM appt WHERE day = ? ORDER BY time", (day,))


def make_server(port, db, today=date.today, password=""):
    if not password:
        raise ValueError("Set TIDYCHAIR_PASSWORD first.")
    store = Store(db)

    class Handler(BaseHTTPRequestHandler):
        def tomorrow(self):
            return (today() + timedelta(days=1)).isoformat()

        def send(self, status, body, headers=()):
            data = body.encode()
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            for key, value in headers:
                self.send_header(key, value)
            self.end_headers()
            self.wfile.write(data)

        def allowed(self):
            want = "Basic " + b64encode(f"salon:{password}".encode()).decode()
            if hmac.compare_digest(self.headers.get("Authorization", "").encode(), want.encode()):
                return True
            self.send(401, "Please log in.", [("WWW-Authenticate", 'Basic realm="Tidychair"')])
            return False

        def health(self):
            try:
                store.for_day(self.tomorrow())
            except sqlite3.Error:
                return self.send(503, "database problem")
            self.send(200, "ok")

        def do_GET(self):
            if self.path == "/health":
                return self.health()
            if not self.allowed():
                return
            if self.path != "/":
                return self.send(404, "Not found")
            day = self.tomorrow()
            rows = "".join(
                f"<p><b>{html.escape(r['time'])} {html.escape(r['name'])}</b> {html.escape(r['phone'])}<br>"
                f"<textarea readonly rows=3 cols=40>{html.escape(reminder(r['name'], r['time']))}</textarea></p>"
                for r in store.for_day(day)) or "<p>No appointments yet.</p>"
            self.send(200, PAGE.format(day=day, rows=rows))

        def do_POST(self):
            if not self.allowed():
                return
            origin = self.headers.get("Origin")
            if origin and urlsplit(origin).netloc != self.headers.get("Host"):
                return self.send(403, "Please use the form on the page.")
            if self.path != "/add":
                return self.send(404, "Not found")
            size = self.headers.get("Content-Length", "")
            if not size.isdecimal() or int(size) > 10_000:
                return self.send(413, "That is too long.")
            form = parse_qs(self.rfile.read(int(size)).decode(errors="replace"))
            name, time, phone = (form.get(k, [""])[0].strip() for k in ("name", "time", "phone"))
            if not name or not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", time):
                return self.send(400, "Please give a name and a time such as 10:30.")
            store.add(self.tomorrow(), time, name, phone)
            self.send(303, "", [("Location", "/")])

        def log_request(self, code="-", size="-"):
            path = self.path if self.path in ("/", "/add", "/health") else "other"
            print(json.dumps({"method": self.command, "path": path, "status": int(code)}), flush=True)

        def log_error(self, *args):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


if __name__ == "__main__":
    server = make_server(int(os.environ.get("PORT", "8000")), os.environ.get("TIDYCHAIR_DB", "tidychair.db"),
                         password=os.environ.get("TIDYCHAIR_PASSWORD", ""))
    print(f"Tidychair is on http://127.0.0.1:{server.server_port}")
    server.serve_forever()
