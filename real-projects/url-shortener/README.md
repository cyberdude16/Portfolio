# URL Shortener ("Snip")

A minimal web app that turns long URLs into short links, built **without AI**
using only the Python standard library: an HTTP server, SQLite, and unit tests.

This project teaches the fundamentals of building web software: HTTP routing,
request handling, databases, and end-to-end testing.

## Features

- Web form to create a short link
- `GET /<code>` returns a 302 redirect to the original URL
- 6-character base62 codes with collision handling
- SQLite persistence (survives restarts)
- URL validation (only `http://` / `https://`)
- End-to-end tests that boot a real server on a random port

## Usage

```bash
python -m shortener.app            # serves on http://127.0.0.1:8000
```

Open http://127.0.0.1:8000, paste a URL, and click Shorten.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Why this builds real skills

| Layer | What you practice |
| --- | --- |
| `shorten.py` | Algorithms (base62), validation with regex |
| `db.py` | SQLite, SQL, schema design |
| `app.py` | HTTP methods, routing, redirects, request bodies |
| `tests/test_app.py` | Real end-to-end testing with a live server |

## Ideas to extend it yourself

- Click tracking: store visit counts and show a stats page
- Custom aliases chosen by the user
- Expiring links
- A JSON API (`POST /api` returns JSON)
