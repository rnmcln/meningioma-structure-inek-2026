# Study summary

**Title.** Variation in operative meningioma care by hospital ownership and bed
size in Germany, 2019 to 2024: a repeated cross-sectional analysis of
administrative data.

## Background and objective

Meningioma is the most frequently reported primary CNS tumour; most are benign
and a substantial proportion are managed operatively. Operative care is
delivered within a hospital sector that is heterogeneous in ownership and size,
yet national administrative data have not described where that care is delivered
or how coded outcomes vary across hospital types. This study describes, from
aggregate §21 KHEntgG data, how operative meningioma discharge episodes are
distributed by hospital ownership and bed-size class, and how in-hospital death,
reoperation, intensive-care use and mechanical ventilation vary across those
characteristics.

Ownership and bed-size class are administrative descriptors and proxies for the
scale and organisation of the institution. They do not measure neurosurgical
capacity or procedure volume, and two hospitals in the same category may differ
entirely in neurosurgical infrastructure. The analysis is descriptive and is not
a volume–outcome or hospital-quality study.

## Data and cohort

- **Source:** InEK DatenBrowser, the public aggregate interface to case-level
  data submitted by German hospitals under §21 of the Hospital Remuneration Act.
  It returns marginal counts plus a hospital distribution register
  (Krankenhaus-Verteilung) that classifies episodes jointly by ownership and
  bed-size class. It does not provide the joint distribution of these
  characteristics with patient-level factors (e.g. age) or with outcome, so
  case-mix adjustment is not possible. Cells with fewer than five cases are
  suppressed at source.
- **Cohort:** discharge episodes with principal diagnosis ICD-10-GM D32.0 and
  procedure OPS 5-015.3 or 5-015.4. D32.0 captures the predominant benign-coded
  cranial meningioma population; administrative diagnosis codes do not provide a
  reliable mapping to WHO grade, and D32.0 does not confirm histology.
- **Denominator (federal-state rates):** Destatis year-end 2022 resident
  population per federal state, applied as a fixed denominator across all years.

## Analysis

Descriptive; no hypothesis tests. Counts and rates are reported with 95% Wilson
intervals and federal-state rates with Poisson intervals. Within ownership and
bed-size strata (pooled 2019–2024), marker counts from the distribution register
are divided by the stratum operative denominator; suppressed cells (about 2% of
episodes) are excluded from numerator and denominator. A small set of
pre-specified contrasts is summarised as absolute risk differences (Newcombe's
method) and risk ratios (Katz log method) with 95% intervals; these quantify the
size of selected differences but, like the stratum intervals, assume independent
episodes and are unadjusted for case mix.

## Key findings

- **Volume and demographics.** 31,117 operative episodes over 2019–2024 (annual
  base counts 5,035 / 4,802 / 4,935 / 5,194 / 5,505 / 5,646); about 72% women;
  mean length of stay fell from 12.2 to 10.5 days.
- **Distribution.** Public hospitals delivered about three-quarters of episodes
  each year (76.4% in 2024). Hospitals with ≥1000 beds delivered a declining
  share (58.0% in 2019 to 52.2% in 2024). The single largest cell, publicly
  owned hospitals of ≥1000 beds, accounted for 53.0% (2019) to 49.3% (2024).
- **Outcomes by structure (pooled).** In-hospital death was lower in the largest
  hospitals (0.8% at ≥1000 beds vs 1.3–1.6% below 800 beds). Reoperation was
  higher in the largest and in public hospitals (about 8.3%) than in the
  smallest (6.1%) and private (4.0%) hospitals. Recorded intensive-care use
  varied widely (64–87%) and is practice-dependent.
- **Pre-specified comparisons.** Reoperation risk ratio public vs private 2.07
  (95% CI 1.73–2.46); reoperation ≥1000 vs <400 beds 1.37 (1.13–1.65);
  in-hospital death ≥1000 vs <1000 beds 0.62 (0.50–0.77); in-hospital death
  public vs private 1.41 (0.93–2.14, compatible with chance); intensive-care use
  non-profit vs private +17.4 percentage points (15.4–19.4).
- **Federal states.** National crude rate 6.15 per 100,000 per year; state-level
  rates ranged from 3.1 (Brandenburg) to 13.4 (Hamburg), reflecting treatment
  location and referral geography rather than population risk.

## Interpretation and limitations

The differences across ownership and bed size are administrative co-occurrences,
not effects: the data show which markers are recorded alongside which hospital
categories, not that ownership or bed size acts on outcome. Lower coded death and
higher coded reoperation in large public hospitals are compatible with referral
of larger, more complex, or recurrent tumours and with coding practice, and
cannot be read as institutional performance. The main limitations are the
administrative rather than histological diagnosis, the inability to link repeated
episodes to individuals, the absence of joint distributions with patient-level
factors (so no case-mix adjustment), source suppression (about 2% unassignable),
and the treatment-location interpretation of federal-state rates. A
risk-adjusted volume–outcome analysis would require patient-level DRG-Statistik
through the Research Data Centre of the Federal Statistical Offices.
