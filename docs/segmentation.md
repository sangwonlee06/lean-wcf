# Corpus and clause segmentation

## Source

`data/source.json` records the corpus: the OPC Confession of Faith page
(https://opc.org/wcf.html, protocol reference [7]), downloaded with `curl` on
2026-12-15. The frozen download is `data/source/opc-wcf-2026-12-15.html`, with
its response headers. `scripts/extract_wcf` turns it into `data/wcf.txt`, and
both files' SHA-256 hashes are recorded. This edition has no scripture proofs
and no proof-reference markers.

Offsets everywhere are 0-based Unicode code-point indices into `data/wcf.txt`
(Python string indices). End offsets are exclusive.

## Pipeline

```bash
scripts/extract_wcf --check   # HTML -> wcf.txt reproduces the recorded hash
scripts/segment               # regenerate clauses.jsonl, nonclause_spans.jsonl, Clauses.lean
scripts/check_segments        # verify hash, coverage, ids, slices, decisions, freshness
```

| File | Kind | Content |
| --- | --- | --- |
| `data/boundaries.jsonl` | decisions | one record for every sentence start inside a section |
| `data/cross_refs.jsonl` | decisions | references from one clause to others |
| `data/antecedents.jsonl` | decisions | proposed pronoun antecedents |
| `data/id-changes.log` | log | every change to clause IDs |
| `data/clauses.jsonl` | generated | `id, chapter, section, clause, start, end, text, cross_refs, notes` |
| `data/nonclause_spans.jsonl` | generated | chapter numbers, chapter titles, section numbers |
| `WCF/Source/Clauses.lean` | generated | IDs and text as data only |

Every decision record names an anchor phrase and its offset. `scripts/segment`
refuses to run unless the anchor occurs at that offset. All verbatim text in
the generated files is sliced from `data/wcf.txt`. New records start with
`review_status: "draft"`. The reasons the segmenter gives are in `reason`, not
in `rationale`, which is reserved for the reviewer.

## Clause policy

1. A clause is an assertion together with every qualification, exception,
   negation, concession or consequence that constrains it.
2. Clause boundaries fall only at sentence starts inside a section: a capital
   letter after `.`, or a new paragraph block. Nothing is split inside a
   sentence, because semicolons and colons in this text mostly introduce
   qualifications or consequences.
3. A new sentence stays in the previous clause when it constrains that clause,
   for example when it opens with *Yet*, *Nevertheless*, *Neither*, *Nor*,
   *So that* / *So as*, or a limiting *But*.
4. A new sentence starts a new clause when it makes its own assertion,
   including after *Therefore*, *Wherefore*, *And therefore*, *For*, or a
   continuative relative (*Which person …*, *All which …*, *In which …*). The
   link back is recorded as a cross-reference.
5. When in doubt, keep sentences together. A later split costs only a suffix
   (a1, a2); merging would retire a permanent ID.

Every sentence start has exactly one record in `boundaries.jsonl`, either
`split: true` with the new clause's ID or `split: false`, and each record
carries its reason. Records marked `unsure: true` are the decisions most in
need of review.

## IDs

IDs have the form `WCF.CC.SS.x`, with chapter and section zero-padded. The
first clause of a section is `a`, unless a split record at the section's first
character gives another ID. IDs are permanent. To split a clause, give the
parts suffixed IDs (`a1`, `a2`) through records in `boundaries.jsonl`, never
renumber, and add a line to `data/id-changes.log`.

## Cross-references and antecedents

`cross_refs` records phrases that point outside their own clause. The kinds
are `demonstrative` (*this covenant*), `relative` (*Which office*), `explicit`
(*thus justified*, *forementioned*), `connective` (*Therefore*,
*Nevertheless* at a clause start) and `contrast` (*Others, not elected*). The
targets are proposed readings.

`notes` holds proposed pronoun antecedents, each marked "proposed". They are
interpretative. The scope so far is pronouns whose antecedent lies outside
their clause, plus a few that are ambiguous inside it. Only the first
occurrence in a clause is annotated, with a remark when later pronouns share
the referent.

## Non-clause spans

`chapter_number` (`CHAPTER 1`), `chapter_title` and `section_number` (`1.`).
The list headings in 1.2 (*Of the Old Testament:* and *Of the New Testament:*)
are kept as clause text inside WCF.01.02.a.
