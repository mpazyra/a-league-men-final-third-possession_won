Final-third ball recoveries vs. normalized regular-season standings in A-League Men (2018/19–2025/26) using FotMob data.
# Final-Third Recoveries & League Performance — A-League Men (2018/19–2025/26)
**Personal & portfolio use only.** Independent sports analytics project; no raw source datasets are redistributed in this repository, and the project is not affiliated with, endorsed by, or licensed from third-party data providers.

Final-third ball recoveries vs. normalized regular-season standings in A-League Men (2018/19–2025/26) using FotMob data.

Examines whether possession won in the final third relates to regular-season league performance in the Australian A-League Men across 2018/19–2025/26. Because league sizes varied across seasons, table positions were normalized (`0.0` to `1.0` scale) to keep comparisons consistent.

## Key Takeaways
* Weak overall linear correlation: Across the full sample, final-third ball recoveries show a weak positive link with normalized league position ($r = 0.26$, $R^2 = 0.07$).
* Tier gap, not a strict rule: Top-tier team-seasons averaged a `1.06` recovery ratio vs. `0.95` for bottom-tier sides (`0.11` gap relative to the `1.0` league average).
* High seasonal volatility: Pearson correlations shifted sharply across seasons—from `-0.32` in `2023–24` to `0.77` in `2024–25` (average `0.23`).
* Extremes need context: Top 5 ratio appearances all finished in playoff spots, whereas Bottom 5 ratios still included top-of-the-table finishes (e.g., `19-20 | Pos 1`, `23-24 | Pos 2`).

## Slides & Report Breakdown
1. **Overview & Methodology** — Project scope, normalized position scale (`0.0–1.0`), and FotMob source context; in the Power BI report, hovering over visuals reveals extra metadata and context.
   ![Overview & Methodology](slide_01_overview.png)
2. **Overall Correlation & Regression** — Scatter plot with trendline ($r = 0.26$, $R^2 = 0.07$) featuring interactive season tiles that act as cross-filters, plus hover tooltips showing exact team-season details.
   ![Overall Correlation & Regression](slide_02_scatter_ols.png)
3. **Performance by Position Tier** — Average final-third recovery ratios across position tiers relative to the `1.0` league average; interactive report view supports hover tooltips for exact tier values and sample context.
   ![Performance by Position Tier](slide_03_tier_comparison.png)
4. **Seasonal Correlation Volatility** — Season-by-season Pearson $r$ shifts from `-0.32` to `0.77`, with interactive hover tooltips exposing per-season correlation and context details.
   ![Seasonal Correlation Volatility](slide_04_seasonal_pearson.png)
5. **Top 5 vs. Bottom 5 Ratios** — Highest and lowest recovery ratios alongside table context; hovering over bars in the report surfaces detailed team-season breakdown.
   ![Top 5 vs. Bottom 5 Ratios](slide_05_top_bottom_ratios.png)

## Repository Structure
* `python/` — ETL and dataset preparation script *(verify exact filename inside `python/`)*
* `sql/01_vw_aleague_final3rd_analysis.sql` — SQL Server analytical view (`ALeagueScouting`)
* `sql/02_aleague_analysis_queries.sql` — tier comparison and Top/Bottom 5 scouting queries
* `slide_01_overview.png` – `slide_05_top_bottom_ratios.png` — exported slide snapshots

## Power BI Interactivity
* The static images in this repository are snapshots of an interactive Power BI report: hover over chart elements for granular tooltips, and use the season tiles on Slide 2 to filter the view dynamically.

## Data, Scope & Transparency
* Scope: Regular-season macro screening layer based on normalized final-third recoveries, not event-level tracking or xG.
* Data source: Reference statistics from FotMob; non-commercial portfolio project.
* AI & verification: Code and query structures were drafted with AI assistance and manually verified for data hygiene, edge cases, and statistical logic.
