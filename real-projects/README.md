# Real Projects

Two fully-tested, dependency-free Python projects: a CLI task manager and a web
URL shortener. Runs on any machine with Python 3.11+ (standard library only).

## Task Tracker CLI (`task-tracker/`)

Terminal task manager with JSON persistence, atomic file writes, and strict
validation.

```bash
cd task-tracker
python -m task_tracker add "Finish portfolio"
python -m task_tracker list
python -m unittest discover -s tests -v
```

## URL Shortener ("Snip") (`url-shortener/`)

Web app that turns long URLs into short links, with routing, redirects, and
SQLite storage.

```bash
cd url-shortener
python -m shortener.app          # serves on http://127.0.0.1:8000
python -m unittest discover -s tests -v
```

Each project's own README includes suggested extensions and its test suite runs
automatically on GitHub Actions.
