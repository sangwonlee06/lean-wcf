# Edition notes: the OPC text and the 1647 text

Status: draft (P3, 2026-12-16; checked again against the P3 prompt the same day). These notes cite only sources opened in this
project, listed under [Sources opened](#sources-opened). Anything those
sources do not establish is marked **not verified**. Confession wording is not
retyped here. Each difference is identified by clause ID and by its record
number (#n) in `data/edition-diff.jsonl`, and the verbatim readings of both
texts are in the generated table `docs/edition-diff.md`.

## Texts compared

**OPC text.** `data/wcf.txt`, built by `scripts/extract_wcf` from
https://opc.org/wcf.html (downloaded with curl on 2026-12-15; SHA-256 values
in `data/source.json`). Clause IDs follow the OPC's chapter and section
numbering.

**1647 text.** Philip Schaff, *The Creeds of Christendom*, vol. III, "The
Westminster Confession of Faith, A.D. 1647", in the Christian Classics
Ethereal Library (CCEL) web edition:
https://www.ccel.org/ccel/schaff/creeds3.iv.xvii.ii.html.
- **How obtained:** downloaded with curl on 2026-12-16 (server date
  19:41:09 GMT; 2,451,202 bytes; SHA-256
  `6f45ea69ecaeac67e1a98b0a640da5f8d69d522eda12b7e3cb75ef221ceaa09b`). Frozen read-only in
  `data/source/schaff-creeds3-wcf/`.
- **Extraction:** `scripts/extract_1647` takes the English column into
  `data/wcf-1647-schaff.jsonl`. Schaff's American-edition inserts and footnotes
  go to `data/wcf-1647-schaff-american.jsonl`.
- **Schaff's own account of the text (opened):** the English follows the 1647
  edition of *The Humble Advice of the Assembly of Divines … concerning a
  Confession of Faith*, printed at London and reprinted at Edinburgh by Evan
  Tyler. Its spelling and punctuation are conformed to modern usage. The
  American changes are inserted in their places, and minor ones are noted in
  footnotes.

**Limits of this comparison.**
1. Schaff's text is a 19th-century modernized edition of one 1647 printing,
   not a facsimile. Spelling and punctuation are therefore not evidence, and
   the comparison ignores case and punctuation.
2. The CCEL page is a transcription of Schaff and contains errors. Six are
   identified below as source errors.
3. According to the OPC preface (opened), the OPC text settled in 1956 derives
   from the 1646 manuscript of Cornelius Burges (edited by S. W. Carruthers),
   not from a 1647 printing. Where that manuscript differs from the 1647
   printing, the two texts will differ. **Not verified:** no manuscript-based
   text and no facsimile of a 1647 printing was opened.

**Method.** `scripts/compare_editions` aligns sections within each chapter by
similarity and compares them word by word. It writes 84 difference records,
each mapped to OPC clause IDs. Spelling-only equivalences, presumed
transcription errors and a layout region are decision records in
`data/edition-normalization.json`, all `draft`.

## Sources opened

| id | what it is used for | URL | retrieved (server date) | in repo |
| --- | --- | --- | --- | --- |
| schaff-creeds3-wcf | 1647 text; American inserts and footnotes | https://www.ccel.org/ccel/schaff/creeds3.iv.xvii.ii.html | 2026-12-16 19:41:09 GMT | yes |
| schaff-creeds1-hist | history of the 1787–1788 American alterations | https://ccel.org/ccel/schaff/creeds1.ix.viii.vii.html | 2026-12-16 19:41:11 GMT | yes |
| opc-preface | OPC account of the 1788, 1887 and 1903 revisions, the 1936 adoption and the 1956 text | https://opc.org/preface.html | 2026-12-16 19:41:11 GMT | no (local) |
| opc-wcf-orig | OPC side-by-side table of original and revised wording | https://opc.org/documents/WCF_orig.html | 2026-12-16 19:43:00 GMT | no (local) |
| opc-confessions | protocol reference [8]; links the table above | https://opc.org/confessions.html | 2026-12-16 19:41:12 GMT | no (local) |
| opc-mesv | context only: corrected text adopted in 1956 | https://opc.org/documents/MESV.html | 2026-12-16 19:41:12 GMT | no (local) |

All were downloaded with curl. Sizes and SHA-256 hashes are in
`data/edition-sources.json`. The protocol's pilot and module scope is from
`docs/protocol.pdf` p.5 (local, not in the repository).

## Scope labels

From protocol p.5:

- **Pilot:** chapters 3, 5 and 9.
- **Pilot-adjacent:** chapters 2, 4, 6, 10 and 17. Their constraints enter the
  pilot only once their scope is documented.
- **Later modules:** soteriology (6–18), metaphysics and epistemology (1–2),
  normative and ecclesial (19–31), eschatology (32–33). Pilot-adjacent
  chapters also belong to these modules.

## 1. Documented revisions

Each of these appears in the comparison and is attributed by at least one
opened source. **None is in the pilot. All belong to the normative and
ecclesial module (19–31).**

| change | OPC clause IDs | records | attribution and sources |
| --- | --- | --- | --- |
| 20.4: the civil magistrate's power to proceed against offenders is removed; only church censures remain | WCF.20.04.b | #49 | American revision of 1788. Sources: opc-preface (1788: chapters 20.4, 23.3, 31.2 revised), schaff-creeds1-hist (the closing phrase of 20.4 omitted), opc-wcf-orig, schaff-creeds3-wcf (footnote) |
| 23.3: section rewritten (no magistrate's authority over church order; magistrates to protect the church and all persons without preference) | WCF.23.03.a, WCF.23.03.b, WCF.23.03.c | #66 | American revision of 1788. Sources: opc-preface, schaff-creeds1-hist (original and altered text), opc-wcf-orig ("completely rewritten"), schaff-creeds3-wcf (insert) |
| 31.1: sentence added (church officers may appoint synods and meet in them) | WCF.31.01.a | #83 | American revision of 1788. Sources: schaff-creeds1-hist (Ch. 31.1–2 altered), opc-wcf-orig, schaff-creeds3-wcf (insert) |
| 31.2 of 1647 omitted (magistrates may call synods). The OPC numbers the remaining sections 31.2–31.4 | omitted at WCF.31.01.a; renumbered: WCF.31.02.a = 1647 31.3, WCF.31.03.a–b = 1647 31.4, WCF.31.04.a = 1647 31.5 | #82 | American revision of 1788. Sources: opc-wcf-orig (paragraph II omitted, III–V renumbered 2–4), schaff-creeds1-hist, opc-preface (names it "31.2"), schaff-creeds3-wcf (footnote; American renumbering in brackets) |
| 24.4: the final sentence on marrying a deceased spouse's kindred is removed | WCF.24.04.a | #74 | PCUSA, 1887. Source: opc-preface (single source for the date); opc-wcf-orig shows the original wording. **Date not verified beyond the OPC preface.** |
| 22.3: the final sentence (refusing a lawful oath is sin) is removed | WCF.22.03.a | #59 | PCUSA, 1903; kept by the OPC in 1936. Sources: opc-preface, opc-wcf-orig (intro: the OPC kept only the deletions in chapters 22 and 25) |
| 25.6: the identification of the pope as Antichrist is removed. The comparison finds no other difference in 25.6, so the rest of the 1903 rewrite was not kept | WCF.25.06.a | #75 | PCUSA, 1903; only the deletion kept by the OPC in 1936. Sources: opc-preface, opc-wcf-orig |

Two 1903 changes were **not** kept, and the comparison is consistent with
that:

- **16.7:** the OPC text matches the 1647 text apart from one article (#39)
  and one compounding (#40). The opc-preface says the 1903 rewrite of 16.7
  was not kept.
- **Chapters 34–35 and the Declaratory Statement:** `data/wcf.txt` has 33
  chapters and no declaratory statement.

The Larger Catechism changes the OPC preface mentions (answers 109 and 142)
are outside this corpus and were not examined.

### Later OPC actions on the Confession text

What the opened sources say about OPC actions after the 1936 adoption:

- **1951–1956 (text settled):** a Committee on Texts and Proof Texts brought a
  text to the 1951 General Assembly. Apart from the 1936 revisions, it was
  derived from the Burges manuscript (Carruthers edition). With a few
  corrections it was adopted in 1955, approved by the presbyteries and adopted
  again in 1956. Source: opc-preface. The comparison cannot isolate these
  corrections from the other differences in §3, so **which differences come
  from them is not verified**.
- **After 1956:** the opc-preface presents the Confession text "as settled
  upon in 1956". The later General Assembly actions it records (1967–2004)
  concern proof texts, mostly for the Catechisms, not the wording of the
  Confession. No amendment to the Confession text after 1956 is recorded in
  the opened sources.
- **2025 Modern English Study Version:** presented to the 2025 General
  Assembly. opc-confessions states that it is for study and not part of the
  doctrinal Standards, so it is not an amendment.
- **Not verified:** the opened copy of the preface carries no date of its
  own, and the latest event it reports is from 2004. No General Assembly
  minutes were opened. A Confession amendment after that point would not
  appear in these sources. Some reassurance comes from the corpus itself:
  `data/wcf.txt` is the text the OPC published on 2026-12-15, and every
  difference between it and the 1647 text is listed here.

## 2. Minor readings shared with the American edition

At these points the OPC agrees with the American-edition reading that Schaff
records in a footnote, against his 1647 text. Sources: schaff-creeds3-wcf
(footnotes) and the OPC text.

| OPC clause IDs | records | kind | scope |
| --- | --- | --- | --- |
| WCF.05.05.a | #11 | preposition | **pilot** |
| WCF.09.01.a | #23 | added pronoun (subject of the clause) | **pilot** |
| WCF.20.04.a | #48 | singular / plural noun | later (normative) |
| WCF.21.01.a | #51, #52 | preposition; singular / plural noun | later (normative) |
| WCF.22.07.b | #64 | singular / plural noun | later (normative) |

**Not verified:** which church action introduced each reading, and whether
the OPC reading comes from the American edition or from the Burges
manuscript adopted in 1956. Schaff's history (opened) documents only the
20.4, 23.3 and 31 changes. Schaff also notes American readings at other
places where the OPC agrees with his 1647 text, so those points produce no
record.

## 3. Wording differences no opened source explains

The 40 records below are differences in wording. Source for every row: the
two compared texts as opened (opc.org/wcf.html as `data/wcf.txt`, and
schaff-creeds3-wcf). No opened source explains any of them. **Not verified**: each could be a reading of the Burges
manuscript, a variant between 1647 printings, a change in Schaff's
modernization, or a CCEL transcription error. Settling it needs a
manuscript-based text (e.g. the Carruthers edition) or a facsimile of the
1647 printing.

| OPC clause IDs | records | kind | scope |
| --- | --- | --- | --- |
| WCF.03.04.a | #9 | copula present only in 1647 | **pilot** |
| WCF.05.06.a | #12 | singular / plural noun | **pilot** |
| WCF.09.02.a | #24 | verb tense (past in OPC, present in 1647) | **pilot**: may bear on the temporal reading of 9.2; flag for review |
| WCF.02.02.b | #6 | different noun for God as the source of all being | pilot-adjacent (2); may bear on metaphysical predicates; flag for review |
| WCF.06.02.a | #13, #14 | word order of two coordinated nouns | pilot-adjacent (6) |
| WCF.10.01.a | #25 | article form | pilot-adjacent (10) |
| WCF.10.04.a | #28 | singular / plural noun | pilot-adjacent (10) |
| WCF.01.01.a | #1 | different negative prefix on an adjective | later (1–2) |
| WCF.01.02.a | #2 | book table: the OPC names the author of the last book; Schaff's 1647 text does not | later (1–2) |
| WCF.01.02.a | #3 | singular / plural noun | later (1–2) |
| WCF.07.03.a | #15, #16 | verb tense; adjective present only in OPC | later (6–18) |
| WCF.07.04.a | #17 | article present only in 1647 | later (6–18) |
| WCF.08.01.a | #20 | preposition present only in OPC | later (6–18) |
| WCF.08.07.a | #22 | verb form | later (6–18) |
| WCF.13.01.a | #31 | adverb present only in OPC | later (6–18) |
| WCF.13.02.a | #32 | participle in OPC, finite verb in 1647 | later (6–18) |
| WCF.15.03.a | #33, #34 | word order (verb and subject) | later (6–18) |
| WCF.16.03.b | #35 | preposition form | later (6–18) |
| WCF.16.06.a | #38 | opening connective present only in 1647 | later (6–18) |
| WCF.16.07.a | #39 | article form | later (6–18) |
| WCF.18.01.a | #42 | definite / indefinite article | later (6–18) |
| WCF.20.02.a | #47 | conjunction / preposition | later (normative) |
| WCF.21.01.a | #50 | verb form | later (normative) |
| WCF.21.05.a | #54, #55 | preposition form; different adjective | later (normative) |
| WCF.21.07.a | #57 | preposition present only in 1647 | later (normative) |
| WCF.22.07.a | #63 | preposition / conjunction | later (normative) |
| WCF.22.07.b | #65 | adjective in OPC, noun in 1647 (possibly a transcription error; not verified) | later (normative) |
| WCF.23.04.a | #68, #69, #70, #71 | conjunctions; singular / plural magistrate (possessive and pronoun) | later (normative) |
| WCF.24.02.a | #72 | article present only in 1647 | later (normative) |
| WCF.24.04.a | #73 | preposition | later (normative) |
| WCF.27.02.a | #77 | article present only in 1647 | later (normative) |
| WCF.28.07.a | #78 | preposition form | later (normative) |
| WCF.29.02.a | #79 | possessive / definite article | later (normative) |

## 4. Differences with no textual weight

- **Compounding (25 records):** the same letters divided into words
  differently, e.g. a two-word form in 1647 and one word in the OPC. Records
  #4, #5, #8, #10, #18, #26, #27, #29, #30, #36, #37, #40, #41, #43, #44,
  #46, #56, #58, #60, #61, #62, #67, #76, #81, #84. Pilot: #8 (WCF.03.02.a)
  and #10 (WCF.03.04.a). Pilot-adjacent: #4, #5 (chapter 2), #26, #27
  (chapter 10) and #41 (WCF.17.02.a). All others are in later modules.
  Source: the two compared texts as opened.
- **Spelling (not recorded as differences):** two spelling-only equivalences
  are applied before comparison, in 6.1 and 8.1 (see
  `data/edition-normalization.json`).
- **Punctuation and capitalization:** not compared. Schaff modernized them,
  and the OPC preface says the OPC regularized spelling and capitalization
  but kept the original punctuation.

## 5. Errors in the comparison source

Six readings of the CCEL transcription are treated as transcription errors,
not as 1647 readings. Source: schaff-creeds3-wcf as opened.

- **Pilot-adjacent:** #7 WCF.02.03.a.
- **Later modules:** #19 WCF.07.06.a and #21 WCF.08.02.a (6–18); #45
  WCF.19.06.b, #53 WCF.21.05.a and #80 WCF.29.08.a (normative).
- **Pilot:** none. Each rests
on internal evidence only: a non-word, a duplicated syllable, a reading
without sense in context, or the same phrase spelled correctly earlier in
the same 1647 section. Reasons are in `data/edition-normalization.json`.
**Proposed, not verified against a printed 1647 text.**

## Flags: what could not be verified

1. The origin of the 40 unexplained wording differences (§3) and of the six
   American-edition agreements (§2). Needed: the Carruthers edition of the
   Burges manuscript and/or a facsimile of a 1647 printing.
2. The six source-error decisions (§5).
3. The 1887 date for 24.4 and the 1903 date for 22.3 and 25.6 rest on the
   OPC preface alone. The 1936 and 1955–56 OPC actions rest on the OPC
   preface and the introduction to opc-wcf-orig. The General Assembly
   minutes and the 1936 report of the Committee on the Constitution were not
   opened.
4. Schaff's 1647 base is one printing, the Evan Tyler Edinburgh reprint.
   Variation among 1647 printings was not examined.
5. Proof texts were not compared. The OPC page has none, and Schaff's are
   footnotes.
6. Whether the OPC amended the Confession text after the latest event the
   opened preface reports (2004). The only later action found, the 2025 study
   version, is not an amendment.

## Reproduce

```bash
scripts/extract_1647 --check      # 1647 text reproduces from the frozen CCEL page
scripts/compare_editions --check  # difference records and table are current
```
