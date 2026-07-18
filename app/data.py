"""
Loads the artifacts produced by worldcup_predictor_v2.ipynb (artifacts/model.pkl).

This module owns all access to the trained model's output. Nothing else in the
app should touch the pickle file directly -- if the artifact schema changes,
this is the only file that needs to change with it.
"""

import joblib
import pandas as pd
import streamlit as st
from pathlib import Path

# Resolved relative to this file, not the process's working directory --
# "../artifacts/model.pkl" broke on Streamlit Cloud because it launches
# from the repo root, not from inside app/, so a relative path pointed
# outside the repo entirely.
ARTIFACT_PATH = Path(__file__).resolve().parent.parent / "artifacts" / "model.pkl"


@st.cache_resource(show_spinner=False)
def load_artifacts() -> dict:
    """Load the trained model bundle once per server process."""
    return joblib.load(ARTIFACT_PATH)


def championship_odds(art: dict) -> pd.Series:
    """Full team -> win-probability table, sorted highest first."""
    return pd.Series(art["win_prob"]).sort_values(ascending=False)


def matchup_probability(art: dict, team_a: str, team_b: str):
    """(P(team_a wins), P(draw), P(team_b wins)) for a hypothetical match."""
    return art["prob_matrix"][(team_a, team_b)]


def all_teams(art: dict) -> list[str]:
    return sorted(t for teams in art["groups"].values() for t in teams)


def team_status(art: dict, team: str) -> str:
    """'FINAL' if still alive for the trophy, else 'OUT'."""
    return "FINAL" if team in art["alive_teams"] else "OUT"
