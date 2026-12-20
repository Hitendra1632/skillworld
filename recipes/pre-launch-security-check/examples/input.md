# EXAMPLE input (fictional)

Invented app, people and code. "StudioSlot" does not exist; every name, secret and number below is made up for this example. The secrets shown are fake placeholders.

## project_path
A small folder you create from the two files below: `server.js` and `public/app.js` (a Node/Express booking site). No tests, no `.gitignore`.

## app_description
"StudioSlot is a booking site for a yoga studio. Customers sign up, log in, book classes and leave a comment on a class. We keep names, emails, passwords and bookings."

## worries
"Login, and whether one customer can see another customer's bookings."

## launch_setup
"Hosted on a small cloud server, going live in two weeks. Not sure about the domain yet."

## Files

`server.js`:

```js
1  const express = require("express");
2  const cors = require("cors");
3  const jwt = require("jsonwebtoken");
4  const crypto = require("crypto");
5  const db = require("./db");
6  const app = express();
7  app.use(cors());
8  app.use(express.json());
9  app.use(express.static("public"));
10 const SECRET = "EXAMPLE-ONLY-not-a-real-secret";
11
12 app.post("/api/signup", (req, res) => {
13   const hash = crypto.createHash("md5").update(req.body.password).digest("hex");
14   db.run("INSERT INTO users (email, hash) VALUES (?, ?)", [req.body.email, hash]);
15   res.json({ ok: true });
16 });
17
18 app.post("/api/login", (req, res) => {
19   const hash = crypto.createHash("md5").update(req.body.password).digest("hex");
20   db.get("SELECT * FROM users WHERE email = '" + req.body.email + "' AND hash = '" + hash + "'", (err, user) => {
21     if (!user) return res.status(401).json({ error: "wrong email or password" });
22     res.json({ token: jwt.sign({ id: user.id }, SECRET) });
23   });
24 });
25
26 app.get("/api/bookings/:id", (req, res) => {
27   db.get("SELECT * FROM bookings WHERE id = ?", [req.params.id], (err, row) => res.json(row));
28 });
29
30 app.post("/api/comments", (req, res) => {
31   db.run("INSERT INTO comments (class_id, body) VALUES (?, ?)", [req.body.class_id, req.body.body]);
32   res.json({ ok: true });
33 });
34
35 app.get("/api/comments", (req, res) => {
36   db.all("SELECT body FROM comments WHERE class_id = ?", [req.query.class], (err, rows) => res.json(rows));
37 });
38
39 app.listen(3000);
```

`public/app.js` (lines 1 to 8):

```js
1  async function showComments(classId) {
2    const res = await fetch("/api/comments?class=" + classId);
3    const list = await res.json();
4    const box = document.getElementById("comments");
5    box.innerHTML = "";
6    list.forEach(c => { box.innerHTML += "<p>" + c.body + "</p>"; });
7  }
8  // token is kept in localStorage after login
```

## How the example run treats it
- Everything is read-only: the app is not run and nothing is probed.
- Checkpoints: "reached; approved in this example".
- Dependency check: no terminal assumed, so `npm audit` is written as [not run].
