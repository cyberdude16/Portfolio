"""HTTP layer for the URL shortener (stdlib http.server)."""

import html
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urljoin

from .db import LinkStore
from .shorten import generate_code, is_valid_url

FORM_PAGE = """<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Snip — URL shortener</title>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 520px; margin: 80px auto; padding: 0 16px; }}
    h1 {{ font-size: 1.8rem; }}
    form {{ display: flex; gap: 8px; }}
    input[type=url] {{ flex: 1; padding: 10px; font-size: 1rem; }}
    button {{ padding: 10px 18px; font-size: 1rem; cursor: pointer; }}
    .result {{ margin-top: 20px; padding: 12px; background: #eef2ff; border-radius: 6px; word-break: break-all; }}
    .error {{ color: #b00020; }}
  </style>
</head>
<body>
  <h1>Snip — URL shortener</h1>
  <form method="post" action="/">
    <input type="url" name="url" placeholder="https://example.com/very/long/link" required>
    <button type="submit">Shorten</button>
  </form>
  {result}
</body>
</html>
"""


def render_page(result: str = "") -> bytes:
    return FORM_PAGE.format(result=result).encode("utf-8")


def _error(message: str) -> bytes:
    return render_page(f'<p class="error">{html.escape(message)}</p>')


class ShortenerHandler(BaseHTTPRequestHandler):
    server_version = "Snip/1.0"

    def do_GET(self):
        if self.path == "/":
            self._send_html(200, render_page())
            return
        code = self.path.lstrip("/")
        url = self.server.store.lookup(code)
        if url is None:
            self._send_html(404, render_page('<p class="error">Short link not found.</p>'))
            return
        self.send_response(302)
        self.send_header("Location", url)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8", errors="replace")
        url = parse_qs(body).get("url", [""])[0].strip()

        if not is_valid_url(url):
            self._send_html(400, _error("Please provide a valid URL starting with http(s)://"))
            return

        code = self._new_code()
        self.server.store.save(code, url)
        short_url = urljoin(f"http://{self.headers.get('Host', 'localhost')}/", code)
        result = (
            f'<p>Short link created:</p>'
            f'<div class="result"><a href="/{code}">{html.escape(short_url)}</a></div>'
        )
        self._send_html(201, render_page(result))

    def _new_code(self, tries: int = 5) -> str:
        for _ in range(tries):
            code = generate_code()
            if not self.server.store.code_exists(code):
                return code
        return generate_code(length=8)

    def _send_html(self, status: int, body: bytes):
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


def make_server(db_path: str, host: str = "127.0.0.1", port: int = 8000):
    server = ThreadingHTTPServer((host, port), ShortenerHandler)
    server.store = LinkStore(db_path)
    return server


def run(db_path: str = "links.db", port: int = 8000):
    server = make_server(db_path, port=port)
    print(f"Snip running at http://127.0.0.1:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    run()
