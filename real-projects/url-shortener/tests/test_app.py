import os
import re
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shortener.app import make_server  # noqa: E402

CODE_RE = re.compile(rb'<a href="/([A-Za-z0-9]+)">')


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class TestApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmpdir = tempfile.TemporaryDirectory()
        cls.db_path = os.path.join(cls.tmpdir.name, "links.db")
        cls.server = make_server(cls.db_path, port=0)
        cls.port = cls.server.server_address[1]
        cls.base = f"http://127.0.0.1:{cls.port}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.tmpdir.cleanup()

    def shorten(self, url):
        data = urllib.parse.urlencode({"url": url}).encode()
        req = urllib.request.Request(self.base + "/", data=data, method="POST")
        with urllib.request.urlopen(req) as resp:
            self.assertEqual(resp.status, 201)
            body = resp.read()
        match = CODE_RE.search(body)
        self.assertIsNotNone(match, body.decode())
        return match.group(1).decode()

    def test_homepage_loads(self):
        with urllib.request.urlopen(self.base + "/") as resp:
            self.assertEqual(resp.status, 200)
            self.assertIn(b"URL shortener", resp.read())

    def test_create_then_redirect(self):
        target = "https://example.com/docs/page"
        code = self.shorten(target)
        opener = urllib.request.build_opener(NoRedirect)
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            opener.open(self.base + "/" + code)
        self.assertEqual(ctx.exception.code, 302)
        self.assertEqual(ctx.exception.headers["Location"], target)
        ctx.exception.close()

    def test_shortened_url_stored(self):
        code = self.shorten("https://example.com/x")
        self.assertEqual(self.server.store.lookup(code), "https://example.com/x")

    def test_invalid_url_rejected(self):
        req = urllib.request.Request(
            self.base + "/",
            data=urllib.parse.urlencode({"url": "not-a-url"}).encode(),
            method="POST",
        )
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)
        ctx.exception.close()

    def test_unknown_code_404(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(self.base + "/nope99")
        self.assertEqual(ctx.exception.code, 404)
        ctx.exception.close()


if __name__ == "__main__":
    unittest.main()
