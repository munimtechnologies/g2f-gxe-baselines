# G2F 2026 release: numeric genotype file name

Dated 2026-12-07 (UTC). By MV2, Munim, Inc. (mv2@munimtech.com); made with AI agents working in
MV2's name. Text CC BY 4.0, code Apache-2.0.

## What changed

The 2026 Genomes to Fields (G2F) maize GxE release names its numeric genotype file with the suffix
`_numeric`; earlier releases used `_numerical`. `g2f_entry.py` recognised only `_numerical`, so its
release check (run R1) did not find the 2026 numeric genotype file.

One line changed (line 52 of `g2f_entry.py`):

```
old: ("geno_numeric", ("_numerical",)),
new: ("geno_numeric", ("_numerical", "_numeric")),
```

Nothing else in the file changed (same line count). A new test file, `test_g2f_numeric_role.py`,
checks that the 2026 name and the older name are both recognised, that the VCF role and all other
roles are unchanged.

## How it was checked

Job `g2f-entry-fix-v1` (MV2-Compete, 2026-12-05, Dell, python:3.12) downloaded the published
`g2f_entry.py` and its tests from `main`, applied the one counted replacement (exactly 1 match),
and ran the tests: 26 entry and numeric-role tests passed, and the 7 `test_g2f_predict.py` tests
passed as well. The fixed file is 33,919 bytes (sha256
`b0d6f1303d7f977ca4469773f8b4cb09596536d269caee60aaa3c0d13593a25c`).

## What it does not change

No model, prediction or score changed. MV2's 2026 predictions were built separately (job
`g2fsub-2026-v1`) and are not published here before the competition closes.
