<!-- Author: Blaise Albis-Burdige | https://blaiseab.com -->

# NYC Subway Accessibility: Figures from the subway-access Study

**By [Blaise Albis-Burdige](https://blaiseab.com)** | Author, [subway-access](https://github.com/random-walks/subway-access)

*December 2026*

---

## Abstract

Only 157 of New York City's 493 subway stations (31.8%) were ADA-accessible at the April 2026 MTA data pull. The analysis summarized here, which lives in the [`subway-access`](https://github.com/random-walks/subway-access) v0.6.0 library (`examples/accessibility-change-over-time/CASESTUDY.md`), draws an 800 m straight-line radius around each accessible station and overlays 2019-2023 ACS tract data. On that definition, 4,717,140 New Yorkers (55.4%) live in tracts with no accessible station within 800 m. Queens has the largest uncovered population and Staten Island the lowest coverage. Seven accessible stations averaged below 95% elevator uptime over the ten months observed (May 2025 to February 2026), and weighting coverage by uptime moves Manhattan's tract coverage only from 77% to 76%. Tract demographics explain little of who lacks access (*R*² of .026 and .043), and higher-poverty tracts are, if anything, closer to an accessible station. This page reproduces the upstream figures with captions, lists the headline numbers as JSON, and maps each upstream section to the `factor-factory` engine that could implement it, marking which of those engines the upstream study actually ran. Several upstream results need caution, and §4 sets them out.

*Keywords:* ADA accessibility, NYC subway, spatial equity, elevator reliability, subway-access, factor-factory, engine cross-walk

## 1. About this page

The analysis behind this page is published in the upstream `subway-access` library (Albis-Burdige, 2026), which has its own case study, reports and engine-audit appendix (Appendix D). Rather than duplicate it, this repository mirrors its 15 figures, records its headline numbers in `artifacts/headline_numbers.json`, and adds a cross-walk from its sections to `factor-factory` engine families. When the upstream package publishes a new data vintage or revised methods, this repository is updated by bumping the pin and replacing the figures and numbers. This revision follows subway-access 0.6.0, which fixed the station uptime calculation and replaced the upstream equity regression (both described below).

## 2. What the upstream analysis found

At the April 2026 data pull, 157 of 493 active NYC subway stations (31.8%) were ADA-accessible (MTA, 2026). Using an 800 m straight-line (Euclidean) catchment around each accessible station and the 2019-2023 five-year ACS (U.S. Census Bureau, 2024), 1,416 of 2,317 census tracts (61.1%) fall outside every catchment. Those tracts hold 4,717,140 residents, 55.4% of the city's 8,507,596. Queens has the largest uncovered population (1,752,073 residents, 22% tract coverage), Staten Island the lowest coverage rate (9%), and Manhattan the highest (77%). A straight-line radius overstates what a person can actually reach on foot, so these coverage figures are upper bounds on walking access.

Uptime is averaged per elevator over the months actually present in the MTA feed, May 2025 to February 2026 (ten months). On that basis 7 of the 157 accessible stations were below 95%, led by 42 St-Port Authority Bus Terminal at 74.9%. Weighting coverage by uptime moves Manhattan's tract coverage from 77.0% to 76.1% and citywide coverage from 38.9% to 38.3%. Elevator downtime matters at a handful of stations; it is a small part of the coverage gap. Averaging across a station's elevators can also hide the case where the one elevator a rider needs is out.

An earlier version of this page, following subway-access 0.5.1, reported 49 stations below 95% and Manhattan falling to 71%, with 59 St-Columbus Circle at 0.0% for the year. Those figures came from a library bug: outage minutes were summed across every elevator and escalator at a station and divided by a single window, and missing months counted as uptime. Columbus Circle's elevators averaged about 97%. The 0.6.0 release fixed the calculation and restricted it to elevators.

The upstream equity analysis now regresses access on tract disability, senior and poverty rates, with standard errors clustered by neighborhood tabulation area (259 clusters). In a linear probability model for having no accessible station within 800 m, $R^2 = .026$; disability is negatively associated with being uncovered ($b = -1.41$, $p = .008$) and senior rate positively ($b = 0.41$, $p = .040$). In a model for log straight-line distance to the nearest accessible station, $R^2 = .043$; poverty is negatively associated with distance ($b = -2.21$, $p < .001$) and senior rate positively ($b = 0.88$, $p = .027$). Demographics explain little of the variation in access, and higher-poverty tracts are, if anything, closer to an accessible station. Clustering by neighborhood still ignores correlation across neighborhood borders, so these standard errors may be too small. The earlier regression, of the gap score on the same three rates ($R^2 = .202$, senior rate the strongest predictor), was withdrawn upstream because the gap score is built from those rates.

Global Moran's $I$ is positive for the gap score ($I = .23$, $z = 40.87$), the need score ($I = .20$) and the disability rate ($I = .28$), all $p < .001$. For the gap score this is largely by construction: coverage comes from catchment discs, so neighbouring tracts share coverage status. The maps (Figures 4 and 5) are the more useful evidence of where uncovered tracts are: southeastern Queens, central Brooklyn and the northern Bronx.

## 3. Figures and cross-walk

### 3.1 Gallery

The 15 figures in `artifacts/figures/` come from the upstream run and are inlined in notebook 02.

![Figure 1 — Tract-level ADA coverage rate by borough (800 m straight-line catchment, April 2026 MTA data): Staten Island 9%, Manhattan 77%.](../artifacts/figures/figure-1-coverage-by-borough.png)

![Figure 2 — Resident population inside vs. outside the 800 m catchment, by borough. 4.72 M New Yorkers (55.4%) live in uncovered tracts; Queens has the largest uncovered population (1.75 M).](../artifacts/figures/figure-2-gap-population.png)

![Figure 3 — Nominal ADA coverage vs. uptime-weighted coverage, by borough. Uptime weighting moves Manhattan from 77.0% to 76.1% (elevators only, ten observed months).](../artifacts/figures/figure-3-reliability-nominal-vs-effective.png)

![Figure 4 — Tract-level gap score: the equal-weight mean of disability, senior and poverty rates for uncovered tracts, zero for covered tracts. High values concentrate in southeastern Queens, central Brooklyn and the northern Bronx.](../artifacts/figures/figure-4-choropleth-gap-score.png)

![Figure 5 — Tract coverage status (inside vs. outside the 800 m catchment).](../artifacts/figures/figure-5-choropleth-coverage-status.png)

![Figure 6 — Share of tracts covered across the 2017-2023 panel, rising from 17.4% to 35.9%. Upgrade years are sourced for 101 of 157 stations; the other 56 are assigned by a deterministic hash pending MTA records, so part of this progression is synthetic.](../artifacts/figures/figure-6-coverage-progression.png)

![Figure 7 — Pre-period demographics of treated vs. control tracts in the upstream panel. The upstream DiD itself returns an effect of zero by construction, because its outcome cannot vary once a tract is covered (§4).](../artifacts/figures/figure-7-treatment-vs-control-balance.png)

![Figure 8 — Distribution of the need score (equal-weight mean of disability, senior and poverty rates) across 2,317 tracts. Right-skewed.](../artifacts/figures/figure-8-need-score-distribution.png)

![Figure 9 — Coverage rate and tract count by distance to the nearest accessible station. Coverage is total within 800 m and zero beyond it by definition; the figure illustrates the catchment rule rather than testing it.](../artifacts/figures/figure-9-distance-decay.png)

![Figure 10 — Gap score vs. distance to the nearest accessible station, uncovered tracts only, sized by population (Pearson *r* = .42, *p* < .001).](../artifacts/figures/figure-10-gap-vs-distance-scatter.png)

![Figure 11 — Correlations among disability, senior and poverty rates, the need and gap scores, and distance to the nearest accessible station. Disability and poverty correlate at *r* = .70.](../artifacts/figures/figure-11-correlation-heatmap.png)

![Figure 12 — Gap score vs. poverty rate by tract, The gap score contains the poverty rate by definition, so the association is partly built in (§2).](../artifacts/figures/figure-12-gap-vs-poverty-scatter.png)

![Figure 13 — Gap score vs. disability rate by tract. The gap score contains the disability rate by definition (§2).](../artifacts/figures/figure-13-gap-vs-disability-scatter.png)

![Figure 14 — Gap score and poverty rate maps, side by side.](../artifacts/figures/figure-14-gap-vs-poverty-map.png)

![Figure 15 — Gap score and disability rate maps, side by side.](../artifacts/figures/figure-15-gap-vs-disability-map.png)

### 3.2 Engine cross-walk

Notebook 03 maps each upstream section to a `factor-factory` engine family (Random Walks, 2026) and a methods topic shared with the other published case studies. The upstream analysis is mostly hand-rolled; only its Appendix D engine audit calls `factor-factory` (TWFE and Sun-Abraham DiD, augmented synthetic control, RDD and Moran's $I$). The status column says which rows were run upstream and which are proposals from this repository. The structured version is `artifacts/cross_walk.json`.

**Table 1. Cross-walk from upstream CASESTUDY sections to factor-factory engine families**

| Upstream section | factor-factory engine family | Status | Methods topic |
| :--- | :--- | :--- | :--- |
| §3.1 Data sources | — | — | Data provenance sidecars |
| §3.2 Accessibility model | `nyc_geo_toolkit.catchment` (spatial extra) | proposed | Straight-line distance proxies and the network-distance upgrade path |
| §3.3 Need and gap scores | `factor_factory.engines.inequality` (composite indices) | proposed | Composite need indices and sensitivity to weighting |
| §3.4 Reliability-weighted coverage | `factor_factory.tidy.Panel` (reliability-weighted outcomes) | proposed | De jure vs. de facto service delivery |
| §3.5 DiD specification | `factor_factory.engines.did.twfe` | used upstream (Appendix D; ATT ≈ 0 by construction) | Staggered rollout treatment effects |
| §3.5 DiD — staggered adoption robustness | `factor_factory.engines.did.{callaway_santanna,sun_abraham,borusyak_jaravel_spiess}` | Sun-Abraham used upstream; CS and BJS proposed | Cross-estimator agreement |
| §3.5 SAR panel | `factor_factory.engines.spatial.spatial_lag` | proposed | Spatial spillovers and SUTVA violations |
| §3.6 Spatial analysis (weights matrix) | `factor_factory.engines.spatial._base` (weights) | proposed | Spatial weights construction and sensitivity |
| §4.1 System-wide coverage | — | — | Headline-number communication |
| §4.2 Borough disparities | `factor_factory.engines.inequality.theil` (between-borough decomposition) | proposed | Between-group vs. within-group inequality |
| §4.3 Reliability analysis | `factor_factory.engines.changepoint.ruptures_adapter` (uptime regime shifts) | proposed | Operational reliability as outcome |
| §4.4 Temporal progression | `factor_factory.engines.stl.sktime_stl` | proposed | Rollout curves and pre-trend inspection |
| §4.5 Treatment-control balance | `factor_factory.engines.did._base` (balance diagnostics) | proposed | Identifying assumptions |
| §4.6 Model diagnostics | — | — | Diagnostics |
| §4.7 Correlation and equity regression | `factor_factory.engines.panel_reg.pyfixest_adapter` | proposed | Vertical equity |
| §4.8 Moran's I | `factor_factory.engines.spatial.morans_i` | used upstream (Appendix D, $k$-NN $k = 5$) | Spatial autocorrelation |
| §5 Discussion | — | — | Limitations |
| Appendix D — engine audit | `factor_factory.engines.{did,scm,rdd,spatial}` | used upstream | Engine audit as an appendix |

*Note.* Section labels refer to the upstream CASESTUDY (`examples/accessibility-change-over-time/CASESTUDY.md` in `random-walks/subway-access`). A dash marks descriptive sections with no dedicated estimator. "Proposed" rows have not been run.

## 4. Limitations

Everything here inherits the upstream study's limitations, which its §5.3 documents:

- The 800 m radius is straight-line distance, which ignores the street network and overstates walking access.
- The ACS vintage (2019-2023) predates the station data by about three years.
- Upgrade years are sourced for 101 of 157 accessible stations; the other 56 use a deterministic hash-based fallback pending a records request to the MTA Key Station Program.
- The need score weights its three components equally, which is arbitrary.
- The upstream difference-in-differences panel has no outcome that can respond to treatment: the gap score drops to zero by definition once a tract is covered, and the Appendix D engine audit returns ATT ≈ 0 for TWFE, Sun-Abraham and synthetic control for that reason. Figures 6 and 7 describe the rollout; they do not estimate an effect.
- The equity regressions cluster standard errors by neighborhood, which does not fully account for the spatial autocorrelation reported above (§2).
- Station uptime is averaged across a station's elevators and covers ten months of data (§2).

The cross-walk adds a limitation of its own: it is a curation, not an audit. Re-estimating each primary result with the named engine and reporting the differences is future work, and it belongs in the upstream engine-audit appendix.

## 5. Reproducing the figures

`manuscripts/UPSTREAM_REFERENCE.md` gives the recipe: clone `subway-access`, `uv sync`, then `uv run python main.py` in the example directory. The output lands in `reports/` under that directory; copying the figures and numbers back here refreshes this repository.

## References

Albis-Burdige, B. (2026). *subway-access: A Python toolkit for
reproducible NYC subway accessibility analysis* (Version 0.6.0)
[Computer software]. Random Walks. https://github.com/random-walks/subway-access

Metropolitan Transportation Authority [MTA]. (2026). *MTA subway
station catalog and elevator/escalator availability*. Open Data NY /
Socrata. https://data.ny.gov

Random Walks. (2026). *factor-factory: Protocol-based econometrics
engine registry* (Version 1.0.3) [Computer software].
https://github.com/random-walks/factor-factory

U.S. Census Bureau. (2024). *American Community Survey 2019–2023
five-year estimates*. https://www.census.gov/programs-surveys/acs
