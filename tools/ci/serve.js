// Serves the site like GitHub Pages: index.html for folders, 301 to add the slash, 404.html with status 404.
const http = require('http'), fs = require('fs'), path = require('path');
const root = process.argv[2];
const types = {'.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2', '.xml': 'text/xml', '.txt': 'text/plain'};
http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  let f = path.join(root, u);
  try {
    if (fs.statSync(f).isDirectory()) {
      if (!u.endsWith('/')) { r.writeHead(301, {location: u + '/'}); return r.end(); }
      f = path.join(f, 'index.html');
    }
    const body = fs.readFileSync(f);
    r.writeHead(200, {'content-type': types[path.extname(f)] || 'application/octet-stream', 'cache-control': 'no-store'});
    r.end(body);
  } catch (e) {
    r.writeHead(404, {'content-type': 'text/html; charset=utf-8'});
    r.end(fs.readFileSync(path.join(root, '404.html')));
  }
}).listen(8802);
