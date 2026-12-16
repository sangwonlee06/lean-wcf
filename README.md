# lean-wcf

## Purpose

lean-wcf formalizes specified interpretations of the Westminster Confession of
Faith (OPC edition, with American revisions) in Lean 4, following the project
protocol, `docs/protocol.pdf`.

Each doctrine is encoded as a predicate on a model, not as an axiom, and every
premise is tagged as doctrinal (D), interpretative (I), logical background (L)
or test-only (T). Results are reported only as a proof of `False` relative to
named constraints, a verified model, a timeout/unknown, or a textual/structural
flag. They are never reported as showing that the Confession is consistent,
inconsistent or true.

## Scope commitment

From p.4 of the protocol:

> Scope commitment: the research evaluates specified formal readings of one
> identified edition of the WCF, not Christianity as a whole, all Reformed
> traditions, or the theological truth of the Confession.

The protocol itself is kept out of this repository. The copy used is
`docs/protocol.pdf` (git-ignored), SHA-256
`c5d03cb6ec2298453edad6890a3aa2c61e587024daab8f0b704c48cd476f0489`.

## Layout

Folders from the repository blueprint on p.13 of the protocol, with its
descriptions:

| Path | Contents (protocol p.13) |
| --- | --- |
| `WCF/Source` | clause IDs and frozen corpus index |
| `WCF/Semantics` | vocabulary, worlds, time, causation |
| `WCF/Chapters` | chapter-specific satisfaction predicates |
| `WCF/Profiles` | optional interpretation assumptions |
| `WCF/Audit` | proofs, models and conflict checks |
| `tests/` | positive and negative controls |
| `data/` | `mappings.csv`: provenance and review decisions |
| `reports/` | `findings.csv`: categorized results and dependencies |

Working folders:

| Path | Contents |
| --- | --- |
| `WCF/Scratch` | Separate Lake target (`WCFScratch`). `WCF.lean` never imports it. The only place `sorry` and `admit` are allowed |
| `reports/attempts.jsonl` | Failed proof attempts |
| `reviews/` | Reviews |
| `scripts/` | Committed scripts that produce generated files |
| `docs/` | Documentation (the protocol PDF is kept here locally, not committed) |
| `logs/` | `ai-use.md`, the AI-use log |

## Build

You need [elan](https://github.com/leanprover/elan). The `lean-toolchain` file
pins the Lean version to the one Mathlib's revision uses, and elan installs it
on first use.

```bash
lake exe cache get   # download prebuilt Mathlib instead of compiling it
lake build           # build the WCF library
```

Run `lake exe cache get` before the first build, and again after any change to
`lake-manifest.json`. Otherwise Lake compiles Mathlib from source.

The scratch area is not part of the default build. Build it separately with:

```bash
lake build WCFScratch
```

## Corpus and clauses

The corpus is the OPC's Confession of Faith page, frozen in `data/source/` and
recorded in `data/source.json`. Scripts turn it into `data/wcf.txt` and split
that into clauses with permanent IDs (`WCF.CC.SS.x`). See
`docs/segmentation.md` for details. `docs/edition-notes.md` describes how the
OPC text differs from the 1647 text.

```bash
scripts/extract_wcf --check   # wcf.txt reproduces from the frozen HTML
scripts/segment               # regenerate the clause files
scripts/check_segments        # verify the segmentation
```

## Environment used

- OS: macOS 26.4.1 (build 25E253), Apple silicon (arm64)
- elan 4.2.4 (Homebrew `elan-init`)
- Lean 4.37.0 (`leanprover/lean4:v4.37.0`), Lake 5.0.0
- Mathlib `v4.37.0`, commit `b19a33db3379b26e9dd8e640ee93c4f0548fca0a`

## License

MIT. See `LICENSE`.

## Citation

See `CITATION.cff`.
