"""What a visitor sees, as opposed to what the writer was told.

The repo and the site are public. Until December the writer was given the
owner's spare capital, weekly hours and habits, and many lessons quote them
back ("you have zero capital and drop projects"). That is nobody else's
business and teaches a visitor nothing, so those sentences are left out here.
New lessons are written without those details in the first place (see READER in
score.py). The files under curriculum/ and daily/ are not changed.
"""

from __future__ import annotations

import re

# About the owner's own money, hours or habits.
_PRIVATE = re.compile(r"""
 scattered|present_bias|your\ present.bias|have\ present.bias|
 \b(?:8|eight)\ (?:\w+\ )?hours?\b.*\bweek|\b(?:8|eight)\ (?:weekly|focused)\b|
 (?:dropping|abandoning)\ (?:\w+\ )?projects|your\ pattern|until\ you\ have\ spare|you\ cannot\ afford\ to\ execute|
 as\ an\ engineer,|if\ you\ grasp\ this|drop\ (?:pursuits|projects)|you\ (?:quit|drop|abandon)\ |abandoned\ (?:side\ )?project|
 stated\ (?:pace|you|intolerance)|you(?:'|’)ve\ stated|you\ report\ |
 \b(?:zero|no|0|without)\ (?:\w+\ )?(?:capital|jpy|yen)\b|zero-capital|
 for\ you\ (?:specifically|now)|people\ like\ you|your\ (?:situation|constraints?)|wrong\ for\ you|
 your\ (?:current\ )?side[\ -](?:income|project)|(?:limited|low)\ capital|you\ lack|your\ capital\ constraint|
 capital\ (?:reserves\ )?you\ do\ not\ (?:yet\ )?have|a\ junior\ engineer|as\ a\ salaried\ engineer
 """, re.I | re.X)
_SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z¥\"“'‘*])|(?<=[.!?][\"”’])\s+(?=[A-Z¥\"“'‘*])")
_WORKER = re.compile(r"\b(a |an |the )?salaried (?:software )?engineers?(?: in Tokyo)?\b|"
                     r"\ba (?:Tokyo )?software engineer in Tokyo\b", re.I)


def sentences(text: str) -> list[str]:
    return [s for s in _SENTENCE.split(text.strip()) if s]


_POWER = re.compile(r"(?<=[\w)])\^\(?(-?\d+)\)?")
_RAISED = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def public_text(text: str) -> str:
    """Drop sentences about the owner. Paragraphs that lose everything go too."""
    paras = []
    for para in re.split(r"\n\s*\n", text or ""):
        kept = [s for s in sentences(para) if not _PRIVATE.search(s)]
        # Older notes were cut at a fixed length, mid-word. End on a whole sentence.
        if len(kept) > 1 and kept[-1].rstrip().endswith("…"):
            kept.pop()
        if kept:
            paras.append(_WORKER.sub(lambda m: "salaried workers" if m.group(0).lower().endswith("engineers")
                                     else f"{m.group(1) or ''}salaried worker", " ".join(kept)))
    return _POWER.sub(lambda m: m.group(1).translate(_RAISED), "\n\n".join(paras))


def airy(text: str, max_words: int = 48) -> str:
    """Break long paragraphs into short ones, between sentences.

    The writer produces blocks of six or seven sentences. On a phone that is a
    full screen of grey. Lists, tables and quotes are left as they are.
    """
    out = []
    for para in re.split(r"\n\s*\n", text or ""):
        if re.match(r"\s*(?:[-*>|#]|\d+\.)", para) or len(para.split()) <= max_words:
            out.append(para)
            continue
        chunk: list[str] = []
        for s in sentences(para):
            if chunk and len(" ".join(chunk + [s]).split()) > max_words:
                out.append(" ".join(chunk))
                chunk = []
            chunk.append(s)
        # A last line of a few words reads as a mistake; keep it with its neighbour.
        if chunk and len(" ".join(chunk).split()) < 9 and out:
            out[-1] += " " + " ".join(chunk)
        elif chunk:
            out.append(" ".join(chunk))
    return "\n\n".join(out)


def minutes(text: str) -> int:
    return max(1, round(len(text.split()) / 200))
