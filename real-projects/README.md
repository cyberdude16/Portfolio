# Real Projects — Built for Experience, Not Just AI

These are **real, working software projects** that you build and maintain yourself.
They exist so you learn the skills AI can't hand you: designing software,
debugging, writing tests, and shipping. When a client asks "have you done this
before?", these are the honest answer you point to.

Both projects are **100% standard-library Python** (no installs) and each has a
full unit test suite. They run on any machine with Python 3.11+.

## The projects

### 1. Task Tracker CLI (`task-tracker/`)

A terminal task manager with JSON persistence, atomic file writes, and strict
validation. Teaches: dataclasses, file I/O, `argparse`, and test isolation.

```bash
cd task-tracker
python -m task_tracker add "Finish portfolio"
python -m task_tracker list
python -m unittest discover -s tests -v
```

### 2. URL Shortener ("Snip") (`url-shortener/`)

A web app that turns long URLs into short links. Teaches: HTTP servers, routing,
redirects, SQLite, and end-to-end testing against a live server.

```bash
cd url-shortener
python -m shortener.app          # opens on http://127.0.0.1:8000
python -m unittest discover -s tests -v
```

## How to get the real experience

The projects already work and are tested. The point is to **keep going yourself**.
Each README lists extensions. Do them without AI first; use AI only to review
your work after. Suggested order:

1. Pick one extension from a project's README and implement it on your own.
2. Write a test *first* for the new feature (this is called test-driven
   development — the single most valuable habit in this industry).
3. Commit your work to git after every working step (learn to use `git status`,
   `git add`, `git commit`).
4. Only after you're stuck for 30+ minutes, ask AI to review your code — not to
   write it.

## Why these two skills matter on Upwork

| Skill | The Upwork job it unlocks |
| --- | --- |
| HTTP / routing / databases | Web app fixes, landing pages, custom tools |
| Persistence & validation | Data cleaning, migration, reporting |
| Writing tests | Moving from "entry level" to "mid level" fast |
| Git & CI | Any long-term or team project |

## Roadmap after these

When both are done and extended, tackle one full-stack project using a real
framework (Flask, FastAPI, or Django) and deploy it free on Railway / Render /
PythonAnywhere. That deploy step is what makes a portfolio feel real to clients.
