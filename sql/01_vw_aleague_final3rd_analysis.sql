/*
  A-League Men (2018/19-2025/26) - Analytical view for scouting & Power BI.
  Requires: ALeagueScouting database and dbo.vw_aleague_final3rd_analysis view.

  Note: Query structure drafted with AI assistance and manually reviewed against
  report slides. Non-commercial portfolio project using FotMob reference data.
*/

USE ALeagueScouting;
GO

CREATE OR ALTER VIEW dbo.vw_aleague_final3rd_analysis
AS
WITH base AS (
    SELECT
        CAST(season AS VARCHAR(20)) AS season,
        TRY_CAST(reg_season_pos AS INT) AS reg_season_pos,
        TRY_CAST(n_teams AS INT) AS n_teams,
        TRY_CAST(poss_won_final_3rd_per_match AS DECIMAL(10, 4)) AS poss_won_final_3rd_per_match,
        TRY_CAST(season_mean_poss_won_f3_pm AS DECIMAL(10, 4)) AS season_mean_poss_won_f3_pm,
        TRY_CAST(ratio_to_season_mean AS DECIMAL(10, 4)) AS ratio_to_season_mean,
        TRY_CAST(pos_norm AS DECIMAL(10, 4)) AS pos_norm
    FROM dbo.aleague_reg_season_18_26_ready
)
SELECT
    season,
    reg_season_pos,
    n_teams,
    pos_norm,
    poss_won_final_3rd_per_match,
    season_mean_poss_won_f3_pm,
    ratio_to_season_mean,
    CASE
        WHEN pos_norm >= 0.67 THEN 'Top tier'
        WHEN pos_norm >= 0.34 THEN 'Mid tier'
        ELSE 'Bottom tier'
    END AS pos_tier
FROM base;
GO
