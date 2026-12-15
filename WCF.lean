import WCF.Source.Clauses

/-!
# WCF

Root module of the lean-wcf library. It imports the library's modules under
`WCF/Source`, `WCF/Semantics`, `WCF/Chapters`, `WCF/Profiles` and `WCF/Audit`
as they are added.

It must never import anything under `WCF/Scratch`, which is a separate Lake
target (`WCFScratch`) where `sorry` and `admit` are allowed.
-/
