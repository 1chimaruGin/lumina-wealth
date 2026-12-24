# One stream at a time

The repo also keeps a list of side project ideas. The site does not show them, apart from a
closed list on the week pages. This page is about the command line tool.

## Why opportunities are a count, not a list

Income-stream candidates are still collected, scored and filed to
`ideas/inbox/` every day — capture stays free. They are simply **not shown**
daily. Looking at candidates you are not allowed to start is the exact pressure
the one-stream rule exists to remove.

They surface in the **Sunday digest**, ranked. Set
`select.show_streams_in_daily: true` if you disagree.

## The rule that matters

**One stream at a time.** Ideas are captured freely into `ideas/inbox/`; nothing
activates itself. `streams/active.md` holds exactly one active stream, and
`scripts/stream.py` refuses to start a second until the current one passes a gate:

| Route | Condition | What it means |
|---|---|---|
| **A** | First revenue **and** a routine that held (14+ days logged, 10+ actions in the last 21) | It works. `graduate` moves it to `streams/running/` and frees the slot. |
| **B** | The 90-day cycle is complete **and** a written kill/pivot decision is filed | It is over. `archive` writes the decision to `streams/archive/` and frees the slot. |

There is no third route. Route A needs both halves on purpose — revenue without a
routine is luck, and a routine without revenue is a hobby.

```bash
python scripts/stream.py status        # what is running, how far in
python scripts/stream.py activate --name "..." --rung 1-skills \
    --goal "¥100,000 in 90 days" --metric "conversations per week"
python scripts/stream.py log --action "messaged 3 CTOs" --minutes 12
python scripts/stream.py log --revenue 15000 --note "first invoice paid"
python scripts/stream.py gate-check    # exit 0 if you may start something new
python scripts/stream.py graduate --reason "..."          # route A
python scripts/stream.py archive --decision kill --reason "..."   # route B
```

`activate` exits `2` and explains itself when the slot is taken. `--force` exists
for retiring a stream early, and prints what it is you are doing before it does it.

## The scoring rubric

Every stream signal is scored 1–10 on six criteria and reduced to one weighted number.

| Criterion | Weight | Question |
|---|---|---|
| Skill fit | 25% | Can my engineering/AI skills deliver this now? |
| Capital needed | 20% | Can it start at ~¥0? |
| Time to first yen | 20% | Could it earn within ~30 days? |
| Proof of demand | 20% | Are people already paying for something similar? |
| Recurring potential | 10% | Could it become monthly income? |
| Time cost | 5% | Does it fit around a full-time job? |

Each one is also tagged with a ladder rung:
`1-skills` (freelance) → `2-productized` (fixed scope) → `3-product` → `4-assets`.

Weights live in `lumina/rubric.py`; the thresholds that decide what reaches the
brief live in `config/settings.yaml` under `select`.
