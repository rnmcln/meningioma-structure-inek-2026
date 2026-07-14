# meningioma-structure-inek-2026

Reproducibility repository for a national, repeated cross-sectional study of how
operative meningioma care in Germany (2019–2024) is distributed across two
administrative hospital characteristics — **ownership** and **bed-size class** —
and how coded outcomes and resource-use markers vary across them, using
aggregate §21 KHEntgG hospital-discharge data from the InEK DatenBrowser.

Ownership and bed-size class are administrative descriptors from the hospital
distribution register; they do not measure neurosurgical capacity or procedure
volume. The analysis is descriptive. A deep-level study summary is in
[`docs/SUMMARY.md`](docs/SUMMARY.md).

## What is here

```
data/
  README.md              extraction protocol (what to pull from InEK and Destatis)
  query_manifest.csv     every query as a row (definitions only, no results)
  templates/             header-only input files to fill after extraction
src/
  stats.py               Wilson, Newcombe, Katz and Poisson interval estimators
  01_analysis.py         inputs -> derived tables (shares, rates, CIs, effect sizes)
  02_figures.py          derived tables -> figures (300 dpi PNG)
docs/
  SUMMARY.md             deep-level study summary
  DATA_DICTIONARY.md     columns of every input and derived file
derived/                 analysis outputs (generated)
figures/                 figures (generated)
```

The source data are **not** included: they are public but their licensing does
not clearly permit redistribution (see `data/README.md`). The repository ships
the exact queries, the input schema, and the code, so that anyone with a
DatenBrowser account can regenerate every reported value.

## Cohort

Operative discharge episodes with principal diagnosis ICD-10-GM **D32.0** and
procedure **OPS 5-015.3 or 5-015.4**. The unit of analysis is the discharge
episode; repeated admissions of the same person count separately.

## Reproduce

1. Extract the aggregate inputs following [`data/README.md`](data/README.md) and
   place the completed CSVs (schema in `data/templates/`) into `data/`.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the pipeline:
   ```bash
   python src/01_analysis.py     # writes derived/*.csv
   python src/02_figures.py      # writes figures/*.png
   ```

## Checks that should hold

- The 16 federal-state counts sum exactly to the national operative total in
  every year.
- Ownership counts and bed-size counts each reconcile to the base episode count
  per year, minus the suppressed "Rest" remainder (about 2%).
- Pooled stratum denominators equal the sums of the annual assigned categories.

## Data availability and licensing

InEK DatenBrowser outputs (§21 KHEntgG) and Destatis outputs are publicly
accessible through the respective provider portals. Cells with fewer than five
cases are suppressed at source. Reused Destatis material is subject to the Data
Licence Germany – Attribution v2.0 (dl-de/by-2-0). The analysis code in this
repository is released under the MIT Licence (see `LICENSE`).
