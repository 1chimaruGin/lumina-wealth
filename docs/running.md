# How the machine runs

The details behind the [README](../README.md).

## The schedule

| Run | Meant for | What it does |
|---|---|---|
| Daily brief | 11:00 Japan time | Collects, writes `daily/DATE.md`, commits it |
| Weekly digest | Sunday 11:30 Japan time | Writes `digests/YEAR-WEEK.md` |
| Backfill | By hand | Rebuilds days that were missed |
| Dashboard | After each of the above, and on every push that changes content | Builds the site and puts it on GitHub Pages |

GitHub runs scheduled jobs late. Here it is about five hours late every time, so the
first slot is booked about five hours early (`40 20 * * *`). The later slots are there
for a run that is dropped. They stop at once when the day already exists.

The site is rebuilt after the other workflows, not from their pushes. A push made with
`GITHUB_TOKEN` does not start other workflows. Pages sometimes loses a deploy
("No artifacts named github-pages"), so the workflow waits and tries once more.

To look at a branch before it goes live, run the Dashboard workflow by hand and give
its name as `preview_ref`. It appears at `/preview/` until the next normal build.

## Scoring backends

There is no `ANTHROPIC_API_KEY` in this project. Scoring goes through the
**Claude Code CLI**, which authenticates against a Claude subscription.

Set `model.backend` in `config/settings.yaml`:

| Backend | What it needs | Billing |
|---|---|---|
| `claude-code` *(default)* | The `claude` CLI, signed in | Your Claude subscription — nothing per call |
| `api` | `ANTHROPIC_API_KEY` | Per token |
| `offline` | Nothing at all | Free, and much blunter |
| `auto` | — | CLI if present, else a key if present, else offline |

Override for one run with `LUMINA_BACKEND=offline python scripts/compose.py`.

An unavailable backend **degrades to the next one instead of failing the run**,
and every brief names the scorer that actually produced it in its Run notes.
The offline scorer never fakes a summary: it shows the feed's own excerpt,
labelled as an excerpt.

### In GitHub Actions

The workflows install the CLI and authenticate with a long-lived token. Making
that token is a **local** step — GitHub has no way to log into your Claude
account, so it cannot be done from the repo.

**1. On your own machine,** in any normal terminal:

```bash
claude setup-token
```

It opens a browser, you approve with your Claude account, and it prints a
long-lived token.

**2. Give that token to GitHub** as the repo secret
**`CLAUDE_CODE_OAUTH_TOKEN`** — either through the web UI
(Settings → Secrets and variables → Actions → New repository secret) or from
the same terminal:

```bash
gh secret set CLAUDE_CODE_OAUTH_TOKEN --repo 1chimaruGin/lumina-wealth
```

`gh` prompts for the value so the token never lands in your shell history.

That is the only secret the system needs. It is a credential to your Claude
account: treat it like a password, and if it leaks, run `claude setup-token`
again to issue a new one and overwrite the secret.

The workflows check for it before doing anything and fail with a clear error if
it is missing, rather than quietly falling back to the offline scorer.

### Cost control on a subscription

A subscription is not billed per call, so the dollar ceilings in
`config/settings.yaml` are ignored on this backend and **`max_calls_per_run`**
is the ceiling that matters — calls are what a rate limit actually counts. A
day costs 2 calls (one Mind summary, one batch of stream scores); the default
allows 12. Crossing it stops scoring and still writes the brief, saying so.

`data/usage.json` records tokens per run and reports the CLI's equivalent API
price as `equivalent_usd_not_charged`, named so a subscription run is never
misread as a bill.

### Rebuilding

```bash
python scripts/backfill.py --days 7 --overwrite
```

Rebuilding a date is idempotent: it forgets what that run had marked as seen
first, so you get the same brief back rather than a thinner one made of leftovers.

## Adding a source

Add an entry under `mind:` or `streams:` in `config/sources.yaml`:

```yaml
  - id: my_source           # unique; used in state and logs
    name: My Source         # shown in the brief
    kind: rss               # rss | hn_algolia | reddit_rss | producthunt_rss
    url: https://example.com/feed
    section: streams        # mind | streams
    enabled: true
    backfill: true          # can it return items for a past date?
    auth: none              # none | optional | required
    weight: 1.0             # nudges the pre-filter ranking
    notes: "What you checked, and when."
```

Then `python scripts/collect.py` to confirm it returns items. Before adding one,
check three things: that it is still publishing, that it has an RSS feed or an
official API, and that its terms allow automated access. If they do not, set
`enabled: false` with a `disabled_reason` — a recorded decision is worth more
than a silently missing source.

`backfill: true` is the one that matters for history. Only sources with real
date-range queries can rebuild a past day; everything else can only report
"now", and the backfill says so in its Run notes rather than quietly padding.

### Sources that are off

`config/sources.yaml` lists every source, with the reason when one is off. Reddit's
r/JapanFinance feed and r/SideProject group are off because Reddit has answered 404
since 18 November 2026. Indie Hackers and Starter Story have no feed. Acquire.com does
not allow automated access.

A source that fails never stops a run. It is skipped, and the site's "How it works" page
says that it did not answer.

## Secrets

Set these in **Settings → Secrets and variables → Actions**. Nothing is ever
hardcoded, and the repo runs without any of them.

| Secret | Needed for |
|---|---|
| `CLAUDE_CODE_OAUTH_TOKEN` | Scoring. Make it with `claude setup-token`. **The only one you need** |
| `ANTHROPIC_API_KEY` | Only if you switch `model.backend` to `api` |
| `SLACK_WEBHOOK_URL` | Only if `notify.channel: slack` |
| `SMTP_HOST` / `SMTP_PORT` / `SMTP_USER` / `SMTP_PASSWORD` | Only if `notify.channel: email` |
| `PRODUCTHUNT_TOKEN`, `REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` | Optional; upgrades those sources to their APIs |

`GITHUB_TOKEN` is supplied by Actions — the workflows only need `contents: write`.

## Cost

Scoring uses Haiku in batches of eight, behind a two-stage filter: a local
heuristic picks the plausible candidates, and only those reach the model. A
normal day is a handful of calls. On the default `claude-code` backend that is
subscription usage, not a bill — see **Scoring backends** above for the
ceilings that apply.

## Copyright

Only titles, links, short excerpts used transiently for scoring, and generated
summaries are stored. Full article text never is — `lumina/collect.py` caps every
excerpt at 60 words on the way in, and a test enforces it.
