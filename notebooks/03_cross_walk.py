# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///

# %% [markdown]
# # 03 — Cross-walk: upstream sections <-> factor-factory engines <-> methods topics
#
# For each numbered
# section of the upstream `subway-access` v0.6.0 CASESTUDY, we record:
#
# 1. Which `factor-factory` engine family could implement the same
#    computation, and whether the upstream study actually ran it. Most
#    rows are a proposed mapping: the upstream analysis is hand-rolled,
#    and only its Appendix D engine audit calls factor-factory (TWFE and
#    Sun-Abraham DiD, augmented SCM, RDD, Moran's I).
# 2. Which methods topic the section illustrates, so readers of the
#    other case studies can find related material.
#
# The table lives in `artifacts/cross_walk.json` as structured data
# and is re-emitted as a Markdown table via `jc.table` so it renders
# in the jellycell catalogue and in tearsheet exports.

# %% tags=["jc.load", "name=cross_walk_rows"]
import jellycell.api as jc

# Column semantics:
#   upstream_section   — section label in subway-access CASESTUDY.md
#   topic              — what the section computes / discusses
#   ff_engine          — factor_factory.engines.<family>.<method>
#                        ("-" when the section is descriptive rather
#                        than estimator-backed)
#   portfolio_topic    — methods topic
#   status             — "used upstream" (run in the upstream Appendix D
#                        engine audit), "proposed" (a mapping this repo
#                        suggests; never run upstream), or "-" for
#                        descriptive rows
ROWS = [
    {
        "upstream_section": "§3.1 Data sources",
        "topic": "MTA stations + ACS tracts + elevator uptime + tract geometries",
        "ff_engine": "-",
        "portfolio_topic": "Data provenance sidecars",
    },
    {
        "upstream_section": "§3.2 Accessibility model",
        "topic": "800 m straight-line (Euclidean) catchment on tract centroids",
        "ff_engine": "nyc_geo_toolkit.catchment (spatial extra)",
        "portfolio_topic": "Straight-line distance proxies and the network-distance upgrade path",
    },
    {
        "upstream_section": "§3.3 Need and gap scores",
        "topic": "Equal-weight composite of disability, senior, poverty rates",
        "ff_engine": "factor_factory.engines.inequality (composite indices)",
        "portfolio_topic": "Composite need indices and sensitivity to weighting",
    },
    {
        "upstream_section": "§3.4 Reliability-weighted coverage",
        "topic": "Discount nominal coverage by observed uptime fraction",
        "ff_engine": "factor_factory.tidy.Panel (reliability-weighted outcomes)",
        "portfolio_topic": "De jure vs. de facto service delivery",
    },
    {
        "upstream_section": "§3.5 DiD specification",
        "topic": "Twoway fixed-effects panel with tract + period effects",
        "ff_engine": "factor_factory.engines.did.twfe",
        "portfolio_topic": "Staggered rollout treatment effects",
    },
    {
        "upstream_section": "§3.5 DiD — staggered adoption robustness",
        "topic": "CS / SA / BJS heterogeneity-robust DiD estimators",
        "ff_engine": "factor_factory.engines.did.{callaway_santanna,sun_abraham,borusyak_jaravel_spiess}",
        "portfolio_topic": "Cross-estimator agreement as identification check",
    },
    {
        "upstream_section": "§3.5 SAR panel",
        "topic": "Spatial autoregressive extension of the DiD panel",
        "ff_engine": "factor_factory.engines.spatial.spatial_lag",
        "portfolio_topic": "Spatial spillovers and SUTVA violations",
    },
    {
        "upstream_section": "§3.6 Spatial analysis (weights matrix)",
        "topic": "Row-standardized 2 km distance-based weights over 2,317 tracts",
        "ff_engine": "factor_factory.engines.spatial._base (weights)",
        "portfolio_topic": "Spatial weights construction and sensitivity",
    },
    {
        "upstream_section": "§4.1 System-wide coverage",
        "topic": "Descriptive coverage counts, gap populations",
        "ff_engine": "-",
        "portfolio_topic": "Headline-number communication",
    },
    {
        "upstream_section": "§4.2 Borough disparities",
        "topic": "Stratified coverage + mean-distance-to-nearest by borough",
        "ff_engine": "factor_factory.engines.inequality.theil (between-borough decomposition)",
        "portfolio_topic": "Between-group vs. within-group inequality",
    },
    {
        "upstream_section": "§4.3 Reliability analysis",
        "topic": "Station uptime ranking; fragile-station surfacing",
        "ff_engine": "factor_factory.engines.changepoint.ruptures_adapter (uptime regime shifts)",
        "portfolio_topic": "Operational reliability as outcome",
    },
    {
        "upstream_section": "§4.4 Temporal progression",
        "topic": "Coverage share across 7 panel periods (2017-2023)",
        "ff_engine": "factor_factory.engines.stl.sktime_stl",
        "portfolio_topic": "Rollout curves and pre-trend inspection",
    },
    {
        "upstream_section": "§4.5 Treatment-control balance",
        "topic": "Welch's t-tests on pre-treatment covariates",
        "ff_engine": "factor_factory.engines.did._base (balance diagnostics)",
        "portfolio_topic": "Identifying assumptions — parallel trends, no anticipation",
    },
    {
        "upstream_section": "§4.6 Model diagnostics",
        "topic": "Jarque-Bera, skewness, kurtosis, distance-decay plots",
        "ff_engine": "-",
        "portfolio_topic": "Aggressive diagnostics",
    },
    {
        "upstream_section": "§4.7 Correlation and equity regression",
        "topic": "Coverage status and log distance ~ disability + senior + poverty (NTA-clustered SE)",
        "ff_engine": "factor_factory.engines.panel_reg.pyfixest_adapter",
        "portfolio_topic": "Vertical equity quantified",
    },
    {
        "upstream_section": "§4.8 Moran's I",
        "topic": "Global spatial autocorrelation on gap, need, disability",
        "ff_engine": "factor_factory.engines.spatial.morans_i",
        "portfolio_topic": "Spatial autocorrelation as clustering evidence",
    },
    {
        "upstream_section": "§5 Discussion",
        "topic": "Limitations, policy implications, future research",
        "ff_engine": "-",
        "portfolio_topic": "Limitations",
    },
    {
        "upstream_section": "Appendix D — engine audit",
        "topic": "factor-factory engine cross-check of primary results (TWFE/SA DiD, augmented SCM, RDD, Moran's I)",
        "ff_engine": "factor_factory.engines.{did,scm,rdd,spatial}",
        "portfolio_topic": "Engine-audit-as-appendix pattern (directional agreement as check)",
    },
]

STATUS = {
    "§3.5 DiD specification": "used upstream (Appendix D audit; ATT ≈ 0 because the panel outcome cannot vary after treatment)",
    "§3.5 DiD — staggered adoption robustness": "partly: Sun-Abraham used upstream (Appendix D); Callaway-Sant'Anna and BJS proposed",
    "§4.8 Moran's I": "used upstream (Appendix D audit, k-NN k = 5); the primary §4.8 fit is hand-rolled",
    "Appendix D — engine audit": "used upstream",
}
for r in ROWS:
    r["status"] = "-" if r["ff_engine"] == "-" else STATUS.get(r["upstream_section"], "proposed (not run upstream)")

jc.save(
    {"n_rows": len(ROWS), "rows": ROWS},
    "artifacts/cross_walk.json",
    caption=(
        f"Cross-walk: {len(ROWS)} rows mapping subway-access CASESTUDY "
        "sections to factor-factory engine families (used or proposed) "
        "and methods topics."
    ),
    tags=["tearsheet"],
)

# %% tags=["jc.table", "name=cross_walk_table", "deps=cross_walk_rows", "tearsheet"]
import jellycell.api as jc
import pandas as pd

# Reuse the single source list from the cross_walk_rows cell above —
# jellycell scripts execute top-to-bottom in one process, so ROWS is
# already in scope. (A second hand-typed copy previously drifted from
# this one; keeping one list is what "deps=cross_walk_rows" implies.)
rows = ROWS
df = pd.DataFrame(rows, columns=[
    "upstream_section", "topic", "ff_engine", "status", "portfolio_topic",
])
jc.table(
    df,
    name="cross_walk_table",
    caption=(
        "Cross-walk from subway-access v0.6.0 CASESTUDY sections to "
        "factor-factory engine families and methods topics."
    ),
    notes=(
        "Dash (-) in ff_engine marks descriptive sections not backed "
        "by a dedicated estimator. status says whether the upstream study "
        "ran the engine (its Appendix D audit) or the row is a proposed "
        "mapping only."
    ),
)

# %% [markdown]
# ## How to read this table
#
# - **`upstream_section`** is the authoritative pointer. For the actual
#   numbers, equations, and prose, open
#   `examples/accessibility-change-over-time/CASESTUDY.md` in the
#   `random-walks/subway-access` repo.
# - **`ff_engine`** names the `factor-factory` engine family that could
#   implement the section's computation. The upstream analysis is
#   hand-rolled, so this is a mapping, not a record of what ran.
# - **`status`** says which rows were actually run upstream (the
#   Appendix D engine audit) and which are proposals.
# - **`portfolio_topic`** is the methods topic the section illustrates,
#   shared with the other published case studies.
