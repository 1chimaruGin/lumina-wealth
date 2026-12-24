# Lumina Wealth

**Read it: https://1chimarugin.github.io/lumina-wealth/**

One small idea about money, every day. Each day has three short lessons, something to
read, the news that matters and a book worth knowing. Each lesson looks like a banknote,
with its own engraved pattern.

![The main page: three lessons stacked like banknotes](docs/today.png)

## What is on the site

| Page | What you find there |
|---|---|
| **Today** | Three lessons in a wallet, a small tool to play with, one idea to keep, reading, news and a book |
| **Lessons** | Every lesson written so far, in nine subjects. Each one takes a minute or two |
| **Try it** | Eight tools. Move a slider and watch what savings, inflation, debt, fees or patience do |
| **Books** | The one idea in each book, film or manga, and whether it is worth your time |
| **Past days** | A calendar of every day, week pages, and a list of everything worth reading |

It works on a phone and on a desktop, in light and dark, with a keyboard and with a
screen reader. Press `/` to search.

## How a day is made

```
feeds ─ collect ─ choose ─ Claude writes ─ daily/DATE.md ─ site ─ GitHub Pages
                             │
                   curriculum/lessons/   (each lesson is written once and kept)
```

1. A GitHub Action reads about 30 public feeds.
2. It takes the next three topics from a plan of 266 (`curriculum/syllabus.yaml`).
3. Claude writes the lessons, a book note and one line on each headline.
4. The day is saved as `daily/DATE.md` and the site is built from those files.

**When Claude cannot be reached**, no topic is used up and no section is left empty. The
day brings back three earlier lessons and a book note, and says so. The run shows a
warning in the Actions tab with the real reason. The usual one is an expired token:

```bash
claude setup-token
gh secret set CLAUDE_CODE_OAUTH_TOKEN --repo 1chimaruGin/lumina-wealth
```

That token lets the daily run use your Claude subscription to write the lessons. It is
the only secret the site needs.

## Run it on your computer

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt

python scripts/site.py --open            # build the site and show where to open it
python scripts/compose.py --dry-run      # write today to the screen, save nothing
python scripts/compose.py                # write today and save it
python scripts/weekly.py                 # this week's digest
python scripts/backfill.py --days 7      # rebuild the last 7 days
python scripts/collect.py                # test the feeds
python -m pytest tests -q                # tests, no network needed
```

`scripts/recover.py` reads old days again and puts lost lessons and book notes back
into `curriculum/`. It is safe to run twice.

## Change it

| File | What it is for |
|---|---|
| `config/settings.yaml` | Site name, lessons per day, model, limits |
| `config/sources.yaml` | The feeds, and why some are off |
| `config/profile.yaml` | Who the side project ideas are scored for |
| `curriculum/syllabus.yaml` | The 266 topics |
| `curriculum/principles.md`, `books.md` | The ideas to keep and the reading list |
| `templates/site/` | The pages, the styles and the tools |

More detail: [how the machine runs](docs/running.md) and
[the one stream rule for side projects](docs/streams.md).

## What is public

This repo is public, so anyone can read all of it, old versions included.

- **Not on the site:** sentences in old lessons that talk about the owner's money, hours
  or habits. `lumina/public.py` takes them out when the pages are built, and new lessons
  are written for a general reader.
- **Still in the repo:** `config/profile.yaml` (role, city, skills, weekly hours, spare
  capital), `ideas/inbox/` and `streams/` (goals and any revenue you log). Edit these if
  you want them private, or move them to a private repo.

## Layout

```
config/       settings, feeds, profile
curriculum/   the plan, lessons/, notes/ on books, principles
daily/        one file for each day
digests/      one file for each week
lumina/       the code: collect, score, compose, issue (reads days), site
scripts/      the commands above
templates/    the day, the week and the site
data/         what was seen, taught and used
docs/         how the machine runs, and the stream rule
tests/        tests, no network
```

Only titles, links, short excerpts and written summaries are kept, never full articles.
This is for learning. It is not financial advice.
