const http = require('node:http');
const VERSION = process.env.APP_VERSION || 'dev';

http.createServer((req, res) => {
  const status = req.url === '/health' || req.url === '/' ? 200 : 404;
  const body = req.url === '/health' ? JSON.stringify({ ok: true, version: VERSION }) : status === 200 ? 'Book swap list' : 'not found';
  res.writeHead(status);
  res.end(body);
  console.log(JSON.stringify({ time: new Date().toISOString(), path: req.url.split('?')[0], status, version: VERSION }));
}).listen(Number(process.env.PORT || 8787), '127.0.0.1');
