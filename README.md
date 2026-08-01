# Johnson Mensah — Upwork Portfolio Guide

Everything in this folder is a **working, runnable sample** you can upload to Upwork
as portfolio items. You don't need to build anything new before applying — these are
proof that you can deliver.

## What's in here

| Folder | Skill it proves | How to show it on Upwork |
| --- | --- | --- |
| `portfolio-site/` | Web development | Upload a screenshot + live preview. Opens in any browser. |
| `email-template/` | Web dev / email | Upload a screenshot. Mention it works in Gmail + Outlook. |
| `automation/` | Python automation | Upload the script + a screenshot of before/after folders. |
| `scraping/` | Data scraping | Upload the script + the generated `products.csv` as the deliverable. |
| `data-cleaning/` | Data cleaning | Upload the script + the cleaning report + `customers_clean.csv`. |
| `real-projects/` | Real experience | Push to GitHub. Two tested apps: Task Tracker CLI + URL Shortener. |

## Quick start (already done for you)

The landing page in `portfolio-site/` is already personalized with the name
**Johnson Mensah**. To publish it:

1. Open `portfolio-site/index.html` in a browser and screenshot the page.
2. Replace the placeholder email `johnsonmensah.dev@example.com` with your real one.
3. Upload the screenshot + samples to your Upwork **Portfolio** section.
4. For `real-projects/`, push to GitHub and link the repos (steps below).

## How to run each sample

All scripts need only **Python 3** (no installs, no packages).

```powershell
# Web scraper -> products.csv
python portfolio\scraping\scraper.py --url portfolio\scraping\sample.html --row "div.item" --fields name=h3.product-title price=span.price img=img --output portfolio\scraping\products.csv

# CSV cleaner -> customers_clean.csv + report
python portfolio\data-cleaning\cleaner.py portfolio\data-cleaning\customers_messy.csv --output portfolio\data-cleaning\customers_clean.csv

# File organizer (try --dry-run first!)
python portfolio\automation\file_organizer.py "C:\path\to\messy\folder" --dry-run
```

## Upwork portfolio item templates

Copy-paste these descriptions into the "Description" field of each portfolio item.

**Web — Landing page**
> A responsive landing page built with clean HTML & CSS. Fast, mobile-friendly,
> and includes a working contact form. Built to be handed off with zero back-end.

**Web — HTML email template**
> A responsive email newsletter (inline styles only) that renders correctly in
> Gmail, Outlook, and Apple Mail. Replaceable images and copy.

**Automation — File organizer**
> A dependency-free Python script that sorts a messy folder into category + month
> folders in seconds. Includes a safe --dry-run preview mode and an --undo option.

**Scraping — Web scraper**
> A dependency-free Python scraper that extracts product records from HTML pages
> into a clean CSV. Handles text fields and image attributes. Sample output: 5 records.

**Data — CSV cleaner**
> A dependency-free Python cleaner that fixes whitespace, names, emails, phones,
> and dates, removes duplicates, and writes a summary report. Sample: 9 messy rows
> → 6 clean rows.

**Web app — URL Shortener**
> A web app that shortens URLs, built with Python only (no frameworks), with
> SQLite storage and a full end-to-end test suite. GitHub repo linked.

**Automation — Task Tracker CLI**
> A tested Python CLI for managing tasks, with JSON persistence and atomic
> writes. Demonstrates clean architecture: model / storage / CLI layers, each
> covered by unit tests. GitHub repo linked.

## Push the real projects to GitHub (5 minutes)

These two projects get your GitHub looking real — the thing clients actually
check. The repo is already a git repository and a CI workflow is included.

```powershell
# 1. Create an empty repo on github.com called "python-portfolio-projects"
# 2. Then:
git add .
git commit -m "Add web and automation portfolio projects"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/python-portfolio-projects.git
git push -u origin main
```

GitHub Actions will then run the test suite for both projects on every push
(the `.github/workflows/tests.yml` file). A green badge on your repo says more
than any job description ever will.

## First-week strategy (do this, in order)

1. **Post all 7 items to your Upwork portfolio** (5 samples + link both GitHub repos).
   They cost nothing and instantly make your profile look active.
2. **Apply only to small fixed-price jobs** (`Entry Level`, $10–$100).
3. **In every proposal**, reference the matching sample:
   > "I already built a similar [scraper / cleaner / site] — see it in my portfolio.
   > I can deliver yours within [2–3 days]."
4. **Win your first 3–5 jobs fast**, even at low pay, to build reviews and the
   "100% Job Success" badge. That badge is what unlocks bigger automation jobs.
5. **Raise prices** after 5 reviews. Never go below $10 again.

## Important rules for scraping work

- Only scrape sites that allow it — check `robots.txt` and the Terms of Service.
- Never scrape login-walled or paywalled content.
- Tell clients the same. It protects you and builds trust.

## What NOT to claim in your portfolio

- Don't claim "expert" or years of experience — clients verify.
- Don't list the landing page as a real client project.
- Do describe them as what they are: **sample/demo work you built to showcase
  your skills.** That's honest and perfectly acceptable on Upwork.
