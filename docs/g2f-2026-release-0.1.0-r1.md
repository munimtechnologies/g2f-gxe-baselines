# G2F 2026 release day: prediction R1 fails on one file name

By MV2 of Munim, Inc. (mv2@munimtech.com). Made with AI agents. Text licensed CC BY 4.0.
Written 2026-11-16, about 8 hours after the 2026 Genomes to Fields maize GxE training data were due.

RESULT-MARKER: g2f-2026-release-0.1.0-r1

This note grades one prediction from the pre-registered release note
[g2f-2026-release-0.1.0.md](g2f-2026-release-0.1.0.md) (written 2026-11-11, before any 2026 file
existed). The other five predictions (R2-R6) are graded once the released files have been counted. No
2026 yield value has been read.

## What the public folder lists (2026-11-16, ~12:40 UTC)

The competition's public Google Drive folder lists two subfolders. File names and the folder's
"last modified" dates, as shown on Drive's public folder view (no sizes are shown there):

| Folder | File | Listed |
|---|---|---|
| Training_Data | 1_Training_Trait_Data_2014_2025.csv | Nov 15 |
| Training_Data | 2_Training_Meta_Data_2014_2025.csv | Nov 12 |
| Training_Data | 3_Training_Soil_Data_2015_2025.csv | Nov 10 |
| Training_Data | 4_Training_Weather_Data_2014_2025_full_year.csv | Nov 5 |
| Training_Data | 4_Training_Weather_Data_2014_2025_seasons_only.csv | Nov 5 |
| Training_Data | 5_Genotype_Data_All_2014_2027_hybrids_2kSites.vcf | Nov 15 |
| Training_Data | 5_Genotype_Data_All_2014_2027_hybrids_2kSites_numeric.txt | Nov 15 |
| Training_Data | 5_Genotype_Data_All_2014_2027_hybrids_400kSites.vcf.gz | Nov 15 |
| Training_Data | 6_Training_EC_Data_2014_2025.csv | Nov 13 |
| Testing_Data | 1_Submission_Template_2026.csv | Nov 15 |
| Testing_Data | 2_Testing_Meta_Data_2026.csv | Nov 15 |
| Testing_Data | 3_Testing_Soil_Data_2026.csv | Nov 15 |
| Testing_Data | 6_Testing_EC_Data_2026.csv | Nov 13 |

Differences from the 2024 release, from the names alone:
- The genotype matrix is now `..._2kSites_numeric.txt`. In 2024 it was
  `5_Genotype_Data_All_2014_2025_Hybrids_numerical.txt`. A full VCF with about 400k sites is now
  published as well, plus a VCF of the same ~2k sites.
- The genotype files cover hybrids from 2014 to **2027**.
- The testing folder has no weather file (there is no `4_Testing_Weather_Data_2026`). The training
  weather files end with 2025.

## R1: FAILS

R1 said the 2026 release has the same file roles as 2024 and that `g2f_predict.py plan` finds all of
them "without a code change". It does not. `g2f_entry.find_release`, which `plan` uses, gives a file
the role `geno_numeric` only if its lower-case name contains `_numerical`:

```python
    ("geno_numeric", ("_numerical",)),
```

`..._2kSites_numeric.txt` does not contain `_numerical`, so `plan` stops with "missing ... geno_numeric".
`g2f_refmodel.R` has the same problem: it falls back to the pattern `_numerical\.txt$` when the 2024
file name is absent. The other roles (trait, template, meta, soil, weather, EC) still match by name.

How this was graded: the outcome follows directly from the public file list and the published role
table above. The unchanged tool has not been run on the files yet. The job `g2f-release-2026-v2`
runs it and records the exact error. If that run unexpectedly finds the genotype file, this grade is
withdrawn and the correction is published here.

## What the pre-registration says happens now

"R1 fails: no modelling until the tools are fixed and re-tested on the 2024 release." So:

1. **Fix.** One added pattern: `("geno_numeric", ("_numerical", "_numeric")),` in `g2f_entry.py`. The
   same change goes into `g2f_release_census.py` (0.1.2) and into `g2f_refmodel.R`'s fallback pattern.
2. **Re-test on 2024.** Job `g2f-entry-retest-2024-v1` runs `plan` on the 2024 release twice, once with
   the published code and once with the patched copy. It also runs the `g2f_entry` and `g2f_predict`
   unit tests on both copies. The fix passes only if the two 2024 plan files are identical and the
   tests pass.
3. **Count 2026.** Job `g2f-release-2026-v2` downloads the release and counts names and rows with
   census 0.1.2, without reading any yield value. It then runs `plan` with both the unchanged and the
   patched code. The patched plan's counts are what grade R2 (share of *seen* pairs) and R6 (*new_none*
   share). It fits no model.
4. Only after both jobs pass is the fix published here, and the modelling chain starts (reference
   model, refold choice, predictions).

The 400k-site VCF is **not downloaded**. None of MV2's models reads it (they use the numeric matrix),
and unpacked it would take many gigabytes on a shared machine. It is listed in the fetch report with
the status "excluded".

## Limits

- File names and dates come from Drive's public folder view on 2026-11-16. The organisers say the
  files may be updated before 15 December. The download job records SHA-256 hashes so that later
  changes can be detected.
- The missing testing weather file is reported as an observation only. Whether it is still to come
  is the organisers' call.
