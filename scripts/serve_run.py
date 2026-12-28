#!/usr/bin/env python3
"""Show one run live: python3 serve_run.py OUTDIR

Listens on 127.0.0.1 only and serves exactly three things: the viewer, that folder's events.jsonl and autopilot-run.json. The Host header
must name this computer, so another website cannot read the run through your browser.
"""
import argparse, http.server, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VIEWERS = [os.path.join(HERE, "viewer.html"), os.path.join(HERE, "..", "viewer", "index.html")]


def make_server(outdir, port=0, viewer=None):
    viewer = viewer or next(v for v in VIEWERS if os.path.isfile(v))
    routes = {"/": (viewer, "text/html; charset=utf-8"), "/events.jsonl": (os.path.join(outdir, "events.jsonl"), "application/x-ndjson; charset=utf-8"),
              "/autopilot-run.json": (os.path.join(outdir, "autopilot-run.json"), "application/json; charset=utf-8")}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            port_ = self.server.server_address[1]
            if self.headers.get("Host") not in (f"127.0.0.1:{port_}", f"localhost:{port_}"): return self.send_error(403)
            hit = routes.get(self.path.split("?")[0])
            if not hit or not os.path.isfile(hit[0]) or os.path.islink(hit[0]): return self.send_error(404)
            with open(hit[0], "rb") as f: body = f.read()
            self.send_response(200)
            self.send_header("Content-Type", hit[1]); self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store"); self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers(); self.wfile.write(body)

        def log_message(self, *a): pass

    return http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("outdir"); ap.add_argument("--port", type=int, default=0)
    a = ap.parse_args(argv)
    srv = make_server(os.path.abspath(a.outdir), a.port)
    print(f"Watch it at http://127.0.0.1:{srv.server_address[1]}/?live=1   (stop with Ctrl+C)", flush=True)
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
