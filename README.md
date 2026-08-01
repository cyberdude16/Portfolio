# Portfolio

Web development and automation projects by Johnson Mensah. Includes a responsive
portfolio site, HTML email template, Python automation tools, and data scripts —
all dependency-free and covered by automated tests.

🔗 Live site: <https://cyberdude16.github.io/Portfolio/>

## Repository structure

| Folder | Description |
| --- | --- |
| `portfolio-site/` | Responsive landing page (HTML + CSS), deployed to GitHub Pages |
| `email-template/` | Responsive HTML email newsletter (inline styles) |
| `automation/` | Python file organizer CLI |
| `scraping/` | Dependency-free HTML web scraper with CSV output |
| `data-cleaning/` | CSV cleaner with deduplication and a change report |
| `real-projects/task-tracker/` | Tested Python CLI task manager |
| `real-projects/url-shortener/` | Pure-Python web app with SQLite storage |

## Projects

### Sample work

- **Responsive Landing Page** — mobile-first business site with contact form.
- **HTML Email Template** — renders correctly in Gmail, Outlook, and Apple Mail.
- **File Organizer** — sorts a messy folder into category + month folders.
- **Web Scraper** — extracts records from HTML into a clean CSV.
- **CSV Data Cleaner** — normalizes names, emails, phones, and dates; removes duplicates.

### Real projects

- **Task Tracker CLI** — model / storage / CLI layers with JSON persistence and
  atomic writes. 17 unit tests.
- **URL Shortener** — HTTP server, routing, base62 codes, and SQLite persistence.
  16 tests including end-to-end against a live server.

## Running the tests

Requires Python 3.11+ (standard library only — no installs).

```bash
cd real-projects/task-tracker
python -m unittest discover -s tests

cd real-projects/url-shortener
python -m unittest discover -s tests
```

Both suites also run automatically on every push via GitHub Actions
([`.github/workflows/tests.yml`](.github/workflows/tests.yml)), and the site
deploys via [`.github/workflows/pages.yml`](.github/workflows/pages.yml).

## Usage examples

```powershell
# Organize a folder (preview first)
python automation\file_organizer.py "C:\path\to\folder" --dry-run

# Scrape sample product page into CSV
python scraping\scraper.py --url scraping\sample.html --row "div.item" `
  --fields name=h3.product-title price=span.price img=img --output products.csv

# Clean a messy CSV
python data-cleaning\cleaner.py data-cleaning\customers_messy.csv --output customers_clean.csv
```

## License

MIT
