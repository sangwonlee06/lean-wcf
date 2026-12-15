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

TODO: add the scope commitment from p.4 of `docs/protocol.pdf`.
No verified source: the protocol is not yet in this repository.

## Layout

`WCF/Source`, `WCF/Semantics`, `WCF/Chapters`, `WCF/Profiles` and `WCF/Audit`
follow the blueprint on p.13 of the protocol.
TODO: describe each folder from p.13. No verified source: the protocol is not
yet in this repository.

Working folders:

| Path | Contents |
| --- | --- |
| `WCF/Scratch` | Separate Lake target (`WCFScratch`). `WCF.lean` never imports it. The only place `sorry` and `admit` are allowed |
| `tests/` | Tests |
| `data/` | Data files |
| `reports/` | Reports, including `attempts.jsonl` (failed proof attempts) |
| `reviews/` | Reviews |
| `scripts/` | Committed scripts that produce generated files |
| `docs/` | Protocol (`docs/protocol.pdf`) and documentation |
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

## Environment used

- OS: macOS 26.4.1 (build 25E253), Apple silicon (arm64)
- elan 4.2.4 (Homebrew `elan-init`)
- Lean 4.37.0-rc2 (`leanprover/lean4:v4.37.0-rc2`), Lake 5.0.0
- Mathlib `v4.37.0-rc2`, commit `0c200c9b54fe785fbaeea52be8f47c60245788bc`

## License

TODO: not yet chosen. See `LICENSE`.

## Citation

See `CITATION.cff`.
