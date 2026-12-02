# Corrections

This record is meant to be checked. If you find a wrong number, a misaligned row, a misread source, missing credit or a claim stated more strongly than its evidence, please say so.

## How to report

- **Open an issue** with the "Report an error" form: [new correction](https://github.com/thisisntjon/voynich/issues/new?template=correction.yml). Give the file path, claim id (`c-NNN`), finding (`F-NN`) or folio and line, what is wrong, and how to check it.
- **Reran something?** Use the "Report a rerun" form, whether your numbers matched or not: [new rerun report](https://github.com/thisisntjon/voynich/issues/new?template=reproduction.yml).
- A pull request against a reader page (`README.md`, `FINDINGS.md` and the others at the top) is welcome too. Files under `record/` are the snapshot as frozen on 2026-10-19 and are not edited in place: pre-registration stubs pin their exact bytes. A correction to them is logged here instead, and the snapshot stays as it was so that anyone can see what changed.

## What happens to a report

1. The reported error is checked against the files named in the report.
2. It is logged below with the date, what was wrong, how far it reaches, and who reported it, credited by the name they give.
3. Each entry says **which conclusions change and which do not**. A finding whose evidence is affected is re-graded or marked as not recomputed; it is not quietly kept.

Corrections made inside the project before the snapshot are in [`record/.inventory/registers/DECISIONS.md`](record/.inventory/registers/DECISIONS.md) (for example D-063 to D-065, rejected results) and [`record/.inventory/registers/LEARNINGS.md`](record/.inventory/registers/LEARNINGS.md). Results and corrections made after the snapshot are on the [findings register](https://simoneresearch.com/research/voynich/reference/findings/).

## Log

### C-001, 2 December 2026: s45 row alignment at f35r.8 (reported by voynich-swarm)

- **Reported by:** the [voynich-swarm](https://github.com/Ayan-Bandyopadhyay/voynich-swarm) open workshop, step P-L1-011 ("Four native Yale checks trace anomalous separator widths to mistaken alignment", contributor folder `mubadala777`), pinned to this repository at commit 713fa10.
- **What was wrong:** at f35r line 8, s45 assigned the line to the scan detection one row above the real one. The s47 comma gap recorded there, 242 px in [`record/runs/s47/positions.tsv`](record/runs/s47/positions.tsv), is a gap from the line above, so at that locus the period/comma comparison has the wrong sign. Their recount over 121 exact-pair records moves the equal-quire mean period-minus-comma difference from +0.269 as archived to +0.646 with this row left out.
- **How far it reaches:** a check of the s45 alignment in the team's working tree found the same row shift on 6 of 2,441 rows.
- **What does not change:** F-19 (transliterated spaces are physical ink gaps) stands.
- **Not yet recomputed:** the F-04 ink-gap measurement (c-360) and the s47 numbers cited in F-21, F-22 and F-40. Until they are, read those numbers as carrying this defect. The direction of the reported recount is in F-04's favour, which is not a reason to keep the archived value.
- The files under `record/` are left as frozen; this entry is the correction.
