# CLAUDE.md — lean-wcf

## Project

lean-wcf formalizes specified interpretations of the Westminster Confession of
Faith (OPC edition, with American revisions) in Lean 4, following
`docs/protocol.pdf`.

## Encoding rules

- Never declare theological claims with `axiom`. Encode each doctrine as a
  predicate on a model that says when the model satisfies a constraint. Derive
  contradictions only from named hypotheses.
- Tag every premise with one type:
  - **D**: text-derived doctrinal constraint (cites a clause ID)
  - **I**: interpretative bridge, or a definition carrying a contested reading
  - **L**: logical or semantic background, including nonvacuity and existence
    assumptions
  - **T**: test-only or injected fault
- Definitions of freedom, coercion, determination or necessity are type I in
  every profile, including the compatibilist one.
- Nonvacuity and existence assumptions are named premises and appear in every
  dependency set that uses them.
- Never assume S5, frame axioms, constant domains or modal collapse globally.
  State each as a named hypothesis.
- Never separate a qualification from the assertion it constrains. Example: the
  denials in WCF 3.1 of authorship of sin and of coercion stay with the
  ordination clause.

## Integrity rules

- Never edit `review_status`, `reviewer` or `rationale` fields. Only the project
  owner changes them. New records always start as `"draft"`.
- Never change an approved definition, mapping, profile, control or check to
  make a proof, model, test or validation pass. Stop and report instead. Any
  change to an approved item resets it to draft and must be listed in the
  report.
- Never delete, skip or weaken a failing test or check. Report the failure.
- Never retype source text. Extract verbatim spans by script from the frozen,
  hashed file. Download source files with `curl`; never obtain corpus text
  through a web-fetch or summarizing tool.
- Generated files (clause tables, Lean source modules) are produced by committed
  scripts, never edited by hand.
- No `native_decide`, `implemented_by` or `extern` in anything reported. If one
  is unavoidable, record the extra axioms `#print axioms` shows and flag it.
- `sorry` and `admit` are allowed only under `WCF/Scratch/`, which the library
  never imports. Failed proof attempts are logged in `reports/attempts.jsonl`,
  not kept as theorems.
- Cite only sources actually opened in this project. Otherwise write
  "no verified source".

## Reporting rules

- Never say a result shows the WCF is consistent, inconsistent or true. Report
  each result as one of:
  - proof of False relative to named constraints;
  - verified model;
  - timeout/unknown;
  - textual/structural flag.
- A failed proof search is not evidence of consistency. A failed bounded model
  search is inconclusive unless the bound is justified.

## Housekeeping

- Commit at the end of each numbered prompt with the message
  `P<n>: <summary>`.
- Log every session in `logs/ai-use.md`: date, tool and model version if
  available, files changed, what was generated, and any rule that could not be
  followed.
- End each prompt with a short report: what was done, what failed, and what
  needs the project owner's decision.
