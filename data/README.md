# Data: how to obtain the inputs

The aggregate values analysed in this study are **not redistributed** in this
repository. They are publicly accessible from the two source providers, but
their licensing terms do not clearly permit republication. Instead, this file
documents exactly what to extract and in what format, so that every reported
value can be regenerated. Cells with fewer than five cases are suppressed by the
source systems.

Fill the header-only templates in `data/templates/` with the extracted values
and move the completed files into `data/`. The analysis scripts read from
`data/*.csv`.

## Source 1 — InEK DatenBrowser (§21 KHEntgG)

`https://datenbrowser.inek.org` (free account required). For each data year
2019–2024, open the dataset **"Datenlieferung DRG YYYY gruppiert nach YYYY+1"**.
The selection form combines fields by logical AND and returns aggregate
marginal counts on an **Info** tab (Fallzahl = episode count) and a
**Krankenhaus-Verteilung** register that classifies episodes jointly by
ownership (Trägerschaft) and bed-size class (Bettengrößenklasse).

**Operative cohort (used in every query):** principal diagnosis (Hauptdiagnose)
= `D32.0` AND procedure (Prozedur) = `5-015.3` OR `5-015.4`.

`query_manifest.csv` lists every query as a row (year, diagnosis, procedures,
additional filter, register read, and the template it populates). In summary:

| To fill | Query | Read |
|---|---|---|
| `base_year_info.csv` | operative cohort, no extra filter | Info: Fallzahl, sex, length of stay |
| `bedsize_ownership_by_year.csv` | operative cohort, no extra filter | Krankenhaus-Verteilung: episodes by bed-size class × ownership |
| `markers_cohort_prevalence.csv` | operative cohort + one marker filter | Info: Fallzahl (one row per marker per year) |
| `markers_bedsize_ownership_by_year.csv` | operative cohort + reoperation / ICU / ventilation ≥24 h filter | Krankenhaus-Verteilung: marker episodes by bed-size class × ownership |
| `mortality_bedsize_ownership_by_year.csv` | operative cohort + discharge reason 07 | Krankenhaus-Verteilung: deaths by bed-size class × ownership |
| `bundesland_by_year.csv` | operative cohort + one federal state (Bundesland) | Info: Fallzahl (16 states × 6 years) |

**Marker filters** (values for the `marker` column shown in brackets):
in-hospital death (`mortality`) = Entlassungsgrund 07; reoperation
(`reoperation`) = weitere Prozedur 5-983; intensive care (`icu`) = Intensivfälle
"mit"; ventilation ≥24 h / ≥96 h (`vent_ge24h`, `vent_ge96h`) = Beatmungsstunden
"von" 24 / 96; tracheostomy (`tracheostomy`) = weitere Prozedur 5-311.* and
5-312.*; transfusion (`transfusion`) = weitere Prozedur 8-800.*; CSF external
drainage (`csf_evd`) = weitere Prozedur 5-022.*; CSF shunt (`csf_shunt`) =
weitere Prozedur 5-023.*. Procedure families without a selectable parent node
(5-311/5-312, 8-800, 5-022, 5-023) are selected as their full set of terminal
codes.

Verify each query before recording the count: decode the URL `q` parameter and
confirm that `D32.0` and both procedure codes are present.

## Source 2 — Destatis (population denominator)

Federal-state population for `population_denominator.csv`: Fortschreibung des
Bevölkerungsstandes, year-end 31 December 2022 (Zensus 2011 basis), per federal
state, from the Statistical Offices (GENESIS table 12411). The German total on
that date is 84,358,845. A single fixed 2022 denominator is applied to all years
to avoid the discontinuity introduced by the 2022 census rebasing. Reused
Destatis material is subject to the Data Licence Germany – Attribution v2.0
(dl-de/by-2-0).

See `docs/DATA_DICTIONARY.md` for the exact columns of every template.
