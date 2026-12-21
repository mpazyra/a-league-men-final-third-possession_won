/*
  A-League Men (2018/19-2025/26) - Analytical queries for Power BI / scouting review.
  Requires: ALeagueScouting database and dbo.vw_aleague_final3rd_analysis view.

  Note: Query structure drafted with AI assistance and manually reviewed against
  report slides. Non-commercial portfolio project using FotMob reference data.
*/

USE ALeagueScouting;
GO

-- 1. Compare average metrics across regular-season position tiers
SELECT
    pos_tier,
    COUNT(*) AS n_team_seasons,
    ROUND(AVG(pos_norm), 4) AS avg_pos_norm,
    ROUND(AVG(poss_won_final_3rd_per_match), 4) AS avg_poss_won_f3_pm,
    ROUND(AVG(ratio_to_season_mean), 4) AS avg_ratio_to_season_mean
FROM dbo.vw_aleague_final3rd_analysis
GROUP BY pos_tier
ORDER BY avg_pos_norm DESC;

-- 2. Top 5 highest ratio_to_season_mean observations across all seasons
SELECT TOP (5)
    'Highest ratio' AS bucket,
    season,
    reg_season_pos,
    n_teams,
    pos_norm,
    poss_won_final_3rd_per_match,
    ratio_to_season_mean
FROM dbo.vw_aleague_final3rd_analysis
ORDER BY ratio_to_season_mean DESC;

-- 3. Top 5 lowest ratio_to_season_mean observations across all seasons
SELECT TOP (5)
    'Lowest ratio' AS bucket,
    season,
    reg_season_pos,
    n_teams,
    pos_norm,
    poss_won_final_3rd_per_match,
    ratio_to_season_mean
FROM dbo.vw_aleague_final3rd_analysis
ORDER BY ratio_to_season_mean ASC;
