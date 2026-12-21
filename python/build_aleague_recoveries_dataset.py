"""
A-League Men (2018/19-2025/26) — regular-season final-third recoveries ETL.

Note: Pipeline structure and refactoring were drafted with AI assistance and
manually verified for data hygiene, edge cases, and statistical logic.
Non-commercial portfolio project using FotMob reference data.
"""

import os
from pathlib import Path
import numpy as np
import pandas as pd

DEFAULT_DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR = Path(os.getenv("ALEAGUE_DATA_DIR", DEFAULT_DATA_DIR))

INPUT_CSV = DATA_DIR / "aleague_reg_season_18_26.csv"
OUTPUT_CSV = DATA_DIR / "aleague_reg_season_18_26_ready.csv"
CORR_OUTPUT_CSV = DATA_DIR / "season_correlations.csv"

REQUIRED_COLS = [
    "season",
    "reg_season_pos",
    "n_teams",
    "poss_won_final_3rd_per_match",
]


def load_and_clean(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    df = pd.read_csv(path, encoding="utf-8")
    missing = [col for col in REQUIRED_COLS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["season"] = df["season"].astype(str).str.strip()
    for col in ("reg_season_pos", "n_teams", "poss_won_final_3rd_per_match"):
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize league position: 1.0 = champion, 0.0 = bottom team.
    denom = (df["n_teams"] - 1).replace(0, np.nan)
    df["pos_norm"] = ((df["n_teams"] - df["reg_season_pos"]) / denom).round(4)

    season_mean = df.groupby("season")["poss_won_final_3rd_per_match"].transform("mean")
    df["season_mean_poss_won_f3_pm"] = season_mean.round(4)
    df["ratio_to_season_mean"] = np.where(
        season_mean > 0,
        (df["poss_won_final_3rd_per_match"] / season_mean).round(4),
        np.nan,
    )
    return df


def compute_seasonal_correlations(df: pd.DataFrame) -> pd.DataFrame:
    # Drafted with AI assistance; manually checked for sample size and variance guards.
    rows = []
    for season_id, grp in df.groupby("season", sort=False):
        valid = grp.dropna(subset=["pos_norm", "ratio_to_season_mean"])
        if len(valid) >= 3 and valid["ratio_to_season_mean"].nunique() > 1:
            rows.append(
                {
                    "season": season_id,
                    "n": len(valid),
                    "pearson_r": round(
                        float(valid["pos_norm"].corr(valid["ratio_to_season_mean"], method="pearson")),
                        3,
                    ),
                    "spearman_rho": round(
                        float(valid["pos_norm"].corr(valid["ratio_to_season_mean"], method="spearman")),
                        3,
                    ),
                }
            )
    return pd.DataFrame(rows)


def main() -> None:
    df = load_and_clean(INPUT_CSV)

    summary = (
        df.groupby("season", sort=False)
        .agg(
            n_teams=("reg_season_pos", "count"),
            filled_metrics=("poss_won_final_3rd_per_match", "count"),
            season_mean=("poss_won_final_3rd_per_match", "mean"),
        )
        .reset_index()
    )
    print("=== Season Data Completeness ===")
    print(summary.to_string(index=False))

    corr_df = compute_seasonal_correlations(df)
    if not corr_df.empty:
        print("\n=== Seasonal Correlation Analysis ===")
        print(corr_df.to_string(index=False))
        corr_df.to_csv(CORR_OUTPUT_CSV, index=False, encoding="utf-8")
        print(f"\nSeasonal correlations saved to: {CORR_OUTPUT_CSV}")
    else:
        print("\nNo seasons met correlation criteria (n >= 3 and non-constant ratio).")

    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8")
    print(f"\nProcessed dataset saved to: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
