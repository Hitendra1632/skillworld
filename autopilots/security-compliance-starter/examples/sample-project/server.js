const http = require('http');
const crypto = require('crypto');

const SESSION_SECRET = process.env.SESSION_SECRET || 'dev-only-fallback';
const bookings = [];

function hashPassword(password) {
  return crypto.createHash('sha1').update(password).digest('hex');
}

const server = http.createServer((req, res) => {
  console.log(req.method, req.url, req.headers.cookie);
  if (req.url === '/bookings') {
    res.setHeader('Content-Type', 'application/json');
    return res.end(JSON.stringify(bookings));
  }
  res.statusCode = 404;
  res.end('not found');
});

server.listen(3000);
