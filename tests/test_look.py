#!/usr/bin/env python3
"""Every kind of page in a real browser: nothing scrolls sideways, text can be read, buttons can be tapped, "Light or dark" works (tests/look.js).
Needs a built site, node 22+ and Chrome; skipped without them. Run: python3 tests/test_look.py
"""
import functools, http.server, json, os, shutil, subprocess, tempfile, threading, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
MAC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CHROME = next((c for c in (shutil.which("google-chrome"), shutil.which("chromium"), MAC if os.path.exists(MAC) else None) if c), None)


def node_can():
    n = shutil.which("node")
    return bool(n) and subprocess.run([n, "-e", "process.exit(typeof WebSocket==='function'?0:1)"]).returncode == 0


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


@unittest.skipUnless(os.path.isdir(SITE) and CHROME and node_can(), "needs site/, Chrome and node 22+")
class Look(unittest.TestCase):
    def test_every_kind_of_page_at_three_widths_light_and_dark(self):
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=SITE))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
                p = subprocess.run(["node", os.path.join(ROOT, "tests", "look.js"), f"http://127.0.0.1:{srv.server_port}/", CHROME, tmp] + ([os.environ["PICTURES"]] if os.environ.get("PICTURES") else []), capture_output=True, text=True, timeout=240)
        finally:
            srv.shutdown(); srv.server_close()
        self.assertEqual(p.returncode, 0, p.stderr[-800:])
        out = json.loads(p.stdout)
        self.assertEqual(out["found"], []); self.assertGreaterEqual(out["views"], 84)


if __name__ == "__main__":
    unittest.main()
