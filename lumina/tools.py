"""The interactive explainers: what each one asks, and its controls.

The arithmetic and the drawing live in templates/site/static/tools.js, keyed by
the same `key`. `tracks` decides which lesson and which day a tool sits next to,
so every tool needs at least one.
"""

from __future__ import annotations

from datetime import date


def _c(id: str, label: str, lo, hi, step, value) -> dict:
    return {"id": id, "label": label, "min": lo, "max": hi, "step": step, "value": value}


TOOLS = [
    {
        "key": "compound", "lessons": ["int-06", "tim-14", "tim-15", "man-01"],
        "tracks": ["time", "investing", "psychology"],
        "title": "Watch savings grow",
        "ask": "What do small monthly savings become?",
        "lead": "Growth is almost nothing at first. Later it can pass everything you put in. "
                "Drag the years and watch when that happens.",
        "controls": [_c("amt", "You save each month", 5000, 100000, 5000, 20000),
                     _c("ret", "Yearly return", 0, 12, 0.5, 5),
                     _c("yrs", "Years", 1, 40, 1, 30)],
    },
    {
        "key": "inflation", "lessons": ["int-04", "int-05", "his-06", "tim-16"],
        "tracks": ["intelligence", "history", "management"],
        "title": "Watch cash shrink",
        "ask": "What will today's cash still buy?",
        "lead": "The number in your account stays the same. What it can buy gets smaller. "
                "That is inflation.",
        "controls": [_c("amt", "Cash today", 100000, 10000000, 100000, 1000000),
                     _c("rate", "Inflation each year", 0, 10, 0.1, 2),
                     _c("yrs", "Years", 1, 40, 1, 20)],
    },
    {
        "key": "leverage", "lessons": ["mkt-09", "mkt-08", "inv-09", "tim-04"],
        "tracks": ["markets", "crypto", "financing"],
        "title": "Borrow to bet bigger",
        "ask": "What happens to your money if you borrow to invest?",
        "lead": "Borrowed money makes every move bigger, up and down. "
                "A big enough fall takes everything you put in.",
        "controls": [_c("eq", "Your own money", 100000, 5000000, 100000, 1000000),
                     _c("x", "Times borrowed up", 1, 10, 0.5, 3),
                     _c("mv", "The price moves", -50, 50, 1, -20)],
    },
    {
        "key": "cash", "lessons": ["fin-12", "fin-13", "fin-11", "man-02"],
        "tracks": ["financing", "management"],
        "title": "Profit, but no cash",
        "ask": "How can a profitable business run out of money?",
        "lead": "Costs are paid now. Customers pay later. "
                "So a business that grows fast can be short of cash while it makes a profit.",
        "controls": [_c("g", "Sales growth each month", 0, 40, 1, 15),
                     _c("d", "Customers pay after", 0, 120, 5, 60),
                     _c("m", "Profit on each sale", 10, 90, 5, 30)],
    },
    {
        "key": "drawdown", "lessons": ["tim-10", "psy-01", "mkt-08", "inv-06"],
        "tracks": ["time", "psychology", "investing"],
        "title": "Climb back from a loss",
        "ask": "How long does it take to undo a loss?",
        "lead": "Lose half, and you must double what is left to get back. "
                "The fall is quick. The climb is slow.",
        "controls": [_c("loss", "The fall", 5, 80, 5, 40),
                     _c("ret", "Yearly return after it", 1, 15, 0.5, 7)],
    },
    {
        "key": "timerate", "lessons": ["tim-14", "tim-09", "int-06", "tim-26"],
        "tracks": ["time", "investing"],
        "title": "Long and slow, or short and fast",
        "ask": "Which wins: more years or a higher return?",
        "lead": "Two people save ¥20,000 a month. One waits longer. "
                "One gets a better return. See who ends up ahead.",
        "controls": [_c("r1", "Patient person's return", 1, 12, 0.5, 5),
                     _c("y1", "Patient person's years", 5, 40, 1, 30),
                     _c("r2", "Fast person's return", 1, 30, 0.5, 12),
                     _c("y2", "Fast person's years", 1, 40, 1, 10)],
    },
    {
        "key": "checking", "lessons": ["tim-11", "psy-01", "tim-30", "tim-29"],
        "tracks": ["psychology", "markets", "time"],
        "title": "Look less often",
        "ask": "Why does checking your account feel so bad?",
        "lead": "Prices jump up and down every day. Look daily and almost half your looks show a loss. "
                "Look once in ten years and most show a gain. Nothing else changed.",
        "controls": [_c("r", "Average yearly return", 0, 12, 0.5, 7),
                     _c("v", "How much it jumps around", 5, 40, 1, 18)],
    },
    {
        "key": "fees", "lessons": ["inv-04", "inv-03", "mkt-03", "man-07"],
        "tracks": ["investing", "markets", "management"],
        "title": "What a small fee takes",
        "ask": "How much does a 1% fee really cost?",
        "lead": "One percent sounds tiny. But it is taken every year, "
                "and you also lose the growth on it.",
        "controls": [_c("fee", "Yearly fee", 0, 3, 0.05, 1),
                     _c("ret", "Return before the fee", 1, 12, 0.5, 6),
                     _c("yrs", "Years", 5, 45, 1, 35)],
    },
]

BY_KEY = {t["key"]: t for t in TOOLS}


def tool_for(track: str, day: date) -> dict:
    """One tool a day, matched to the day's lesson. Same day, same pick."""
    pool = [t for t in TOOLS if track in t["tracks"]] or TOOLS
    return pool[day.toordinal() % len(pool)]
