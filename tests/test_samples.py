#!/usr/bin/env python3
"""The sample videos: every one listed has a small video, a still, credits and sources."""
import json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import simple_pages as SP  # noqa: E402


class Samples(unittest.TestCase):
    def test_every_video_is_small_credited_and_on_the_page(self):
        with open(os.path.join(ROOT, "site_src", "videos.json"), encoding="utf-8") as f: videos = json.load(f)
        body = SP.samples_body()
        self.assertGreaterEqual(len(videos), 4)
        for v in videos:
            for ext, limit in (("mp4", 8_000_000), ("jpg", 200_000)):
                p = os.path.join(ROOT, "docs", "samples", "videos", f"{v['slug']}.{ext}")
                self.assertLess(os.path.getsize(p), limit, p)
            self.assertTrue(v["pictures"] and v["sources"], v["slug"])
            self.assertIn(f'src="{v["slug"]}.mp4"', body)
        self.assertIn("computer-generated", body)
        self.assertEqual(SP.plain_words(body, new=True), [])
        self.assertNotRegex(body, r"(?i)\bskills?\b(?!/)")   # not even inside a link


if __name__ == "__main__":
    unittest.main()
