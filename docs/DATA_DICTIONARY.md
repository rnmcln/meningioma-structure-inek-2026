# Data dictionary

## Input files (`data/`, filled from `data/templates/`)

### base_year_info.csv
One row per data year.

| column | description |
|---|---|
| year | data year (2019–2024) |
| N | operative-cohort episode count (base denominator) |
| pct_male, pct_female | sex distribution, per cent |
| los_mean, los_sd | mean and SD of length of stay, days |

### bedsize_ownership_by_year.csv
One row per bed-size class × ownership cell per year, from the
Krankenhaus-Verteilung register on the operative query.

| column | description |
|---|---|
| year | data year |
| bettengroessenklasse | bed-size class as returned (e.g. "1000 Betten und mehr", "Rest") |
| traegerschaft | ownership: Öffentlich / Freigemeinnützig / Privat / --- (Rest) |
| faelle | episode count in the cell |

### markers_cohort_prevalence.csv
Cohort-level marker counts (one row per marker per year).

| column | description |
|---|---|
| year | data year |
| marker | one of: mortality, reoperation, icu, vent_ge24h, vent_ge96h, tracheostomy, transfusion, csf_evd, csf_shunt |
| N | episodes carrying the marker (numerator; denominator is base_year_info.N) |

### markers_bedsize_ownership_by_year.csv
Marker counts by structure for the four markers resolvable by structure
(reoperation, icu, vent_ge24h; mortality is supplied separately).

| column | description |
|---|---|
| year, marker | as above |
| bettengroessenklasse, traegerschaft | as in bedsize_ownership_by_year.csv |
| faelle | marker episodes in the cell |

### mortality_bedsize_ownership_by_year.csv
In-hospital deaths (discharge reason 07) by structure.

| column | description |
|---|---|
| year, bettengroessenklasse, traegerschaft | as above |
| deaths | deaths in the cell |

### bundesland_by_year.csv
Operative episodes per federal state per year (16 × 6 rows).

| column | description |
|---|---|
| year | data year |
| bundesland | federal state name |
| N | operative episodes attributed to the treating hospital's state |

### population_denominator.csv
Fixed year-end 2022 resident population per federal state (Destatis).

| column | description |
|---|---|
| bundesland | federal state name (matching bundesland_by_year.csv) |
| population | resident population, 31 December 2022 |

## Derived files (`derived/`, written by `src/01_analysis.py`)

| file | contents |
|---|---|
| marker_prevalence_ci.csv | cohort marker %, per year, with 95% Wilson CI |
| ownership_share_by_year.csv | ownership share of episodes, per year, with CI |
| bedsize_share_by_year.csv | bed-size band share of episodes, per year, with CI |
| outcome_by_bedsize_pooled.csv | pooled marker rate by bed-size band, with CI |
| outcome_by_ownership_pooled.csv | pooled marker rate by ownership, with CI |
| effect_sizes.csv | pre-specified risk differences and risk ratios with 95% CI |
| bundesland_pooled_rate_ci.csv | pooled federal-state rate per 100,000/year, with Poisson CI |
