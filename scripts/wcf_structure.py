"""Shared reading of data/wcf.txt for scripts/segment and scripts/check_segments.

Offsets are 0-based Unicode code-point indices into data/wcf.txt (Python str
indices); an end offset is exclusive.
"""
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TEXT = DATA / "wcf.txt"
SOURCE_META = DATA / "source.json"
BOUNDARIES = DATA / "boundaries.jsonl"
CROSS_REFS = DATA / "cross_refs.jsonl"
ANTECEDENTS = DATA / "antecedents.jsonl"
CLAUSES = DATA / "clauses.jsonl"
NONCLAUSE = DATA / "nonclause_spans.jsonl"
LEAN_OUT = ROOT / "WCF" / "Source" / "Clauses.lean"

ID_RE = re.compile(r"^WCF\.(\d{2})\.(\d{2})\.([a-z][0-9]*)$")


@dataclass
class Section:
    chapter: int
    number: int
    num_start: int   # start of the "N." marker
    num_end: int     # end of the "N." marker
    body_start: int  # first character of the section text
    body_end: int    # end of the section text (trailing whitespace excluded)

    @property
    def key(self) -> str:
        return f"WCF.{self.chapter:02d}.{self.number:02d}"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_text() -> str:
    return TEXT.read_text(encoding="utf-8")


def recorded_text_hash() -> str:
    return json.loads(SOURCE_META.read_text(encoding="utf-8"))["text_sha256"]


def read_jsonl(path: Path) -> list:
    rows = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit(f"FAIL: {path.name} line {n}: {e}")
    return rows


def parse(text: str):
    """Return (headings, sections).

    headings: list of dicts {chapter, number_span, title_span}
    sections: list of Section, in text order
    """
    heads = []
    for m in re.finditer(r"^CHAPTER (\d+)\n([^\n]+)$", text, re.M):
        heads.append({
            "chapter": int(m.group(1)),
            "number_span": (m.start(), m.start() + len(f"CHAPTER {m.group(1)}")),
            "title_span": (m.start(2), m.end(2)),
        })
    marks = [(h["number_span"][0], "H", h) for h in heads]
    marks += [(m.start(), "S", m) for m in re.finditer(r"^(\d+)\. ", text, re.M)]
    marks.sort(key=lambda x: x[0])
    sections, chapter = [], None
    for i, (pos, kind, obj) in enumerate(marks):
        if kind == "H":
            chapter = obj["chapter"]
            continue
        nxt = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        body_end = pos + len(text[pos:nxt].rstrip())
        num = int(obj.group(1))
        sections.append(Section(chapter, num, pos, pos + len(obj.group(1)) + 1, obj.end(), body_end))
    # structural sanity: chapters 1..33 in order, sections numbered 1..n in each
    if [h["chapter"] for h in heads] != list(range(1, 34)):
        raise SystemExit("FAIL: chapter headings are not CHAPTER 1..33 in order")
    by_ch = {}
    for s in sections:
        by_ch.setdefault(s.chapter, []).append(s.number)
    for ch, nums in by_ch.items():
        if nums != list(range(1, len(nums) + 1)):
            raise SystemExit(f"FAIL: chapter {ch} sections are not numbered 1..n: {nums}")
    return heads, sections


def sentence_starts(text: str, sec: Section) -> list:
    """Candidate clause boundaries inside a section: a capital letter after
    sentence-final punctuation, or the first character of a new paragraph
    block (after a blank line). The section's first character is excluded."""
    body = text[sec.body_start:sec.body_end]
    cands = set()
    for m in re.finditer(r"[.?!]\s+(?=[A-Z])", body):
        cands.add(sec.body_start + m.end())
    for m in re.finditer(r"\n\n+(?=\S)", body):
        cands.add(sec.body_start + m.end())
    cands.discard(sec.body_start)
    return sorted(cands)


def section_at(sections, offset: int):
    for s in sections:
        if s.body_start <= offset < s.body_end:
            return s
    return None
