"""
World Cup 2026 Predictor -- Streamlit front end.

This file only handles page layout. Data access lives in data.py, visual
styling in style.py, and reusable markup in components.py -- so changing
what the app shows, how it looks, or where the numbers come from never
means editing the same file.

Run locally with:  streamlit run app.py
"""

import streamlit as st

from data import load_artifacts, championship_odds, matchup_probability, all_teams, team_status
from style import inject_global_css
import components as ui

st.set_page_config(page_title="WC26 Predictor", page_icon=":material/sports_soccer:", layout="centered")

if "theme_mode" not in st.session_state:
    st.session_state.theme_mode = "light"

inject_global_css(st.session_state.theme_mode)

art = load_artifacts()

# ---- Top bar -------------------------------------------------------------
bar_l, bar_r = st.columns([6, 1])
with bar_l:
    st.markdown(
        """
        <div style="padding-bottom:16px; margin-bottom:8px; border-bottom:1px solid var(--line);">
          <div style="font-weight:700; font-size:15px; color:var(--ink);">WC26 <span style="color:var(--ink-sub); font-weight:500;">predictor</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with bar_r:
    label = "Dark" if st.session_state.theme_mode == "light" else "Light"
    if st.button(label, use_container_width=True):
        st.session_state.theme_mode = "dark" if st.session_state.theme_mode == "light" else "light"
        st.rerun()
st.caption(f"model: {art['model_name']}")

tab_odds, tab_groups, tab_matchup, tab_method = st.tabs(["Odds", "Groups", "Matchup", "Methodology"])

# ---- Odds tab --------------------------------------------------------------
with tab_odds:
    team_a, team_b = art["final_teams"]
    pick = art["final_pick"]
    st.markdown(
        ui.market_card(
            eyebrow="Final &middot; July 19 &middot; MetLife Stadium",
            title="Who wins the World Cup?",
            team_a=team_a, pct_a=pick["spain_trophy"] * 100, sub_a="model favorite",
            team_b=team_b, pct_b=pick["argentina_trophy"] * 100, sub_b="defending champion",
        ),
        unsafe_allow_html=True,
    )

    st.markdown("<h2 style='font-size:14px; font-weight:600; color:var(--ink-sub); "
                "text-transform:uppercase; letter-spacing:0.04em; margin:26px 0 10px;'>"
                "Championship odds</h2>", unsafe_allow_html=True)

    odds = championship_odds(art)
    top_n = st.slider("Show top", 5, len(odds), 10, label_visibility="collapsed")
    max_pct = odds.iloc[0] * 100
    rows_html = "".join(
        ui.odds_row(i + 1, team, pct * 100, max_pct, team_status(art, team))
        for i, (team, pct) in enumerate(odds.head(top_n).items())
    )
    st.markdown(rows_html, unsafe_allow_html=True)

    st.caption(f"{art['n_sims']:,} simulated tournaments &middot; trained on {art['n_train_rows']:,} matches",
               unsafe_allow_html=True)

# ---- Groups tab ------------------------------------------------------------
with tab_groups:
    st.caption("Final standings from the actual 2026 group stage.")
    letters = sorted(art["standings"].keys())
    cols = st.columns(2)
    for i, g in enumerate(letters):
        with cols[i % 2]:
            st.markdown(ui.group_card(g, art["standings"][g]), unsafe_allow_html=True)

# ---- Matchup tab -----------------------------------------------------------
with tab_matchup:
    st.caption("Pick any two teams to see the model's head-to-head odds.")
    teams = all_teams(art)
    c1, c2 = st.columns(2)
    team_a = c1.selectbox("Team A", teams, index=teams.index("Spain") if "Spain" in teams else 0)
    team_b = c2.selectbox("Team B", teams, index=teams.index("Argentina") if "Argentina" in teams else 1)

    if team_a == team_b:
        st.warning("Pick two different teams.")
    else:
        p_a, p_draw, p_b = matchup_probability(art, team_a, team_b)
        st.markdown(
            ui.market_card(
                eyebrow="Hypothetical &middot; neutral venue",
                title=f"{team_a} vs {team_b}",
                team_a=team_a, pct_a=p_a * 100, sub_a="win",
                team_b=team_b, pct_b=p_b * 100, sub_b="win",
            ),
            unsafe_allow_html=True,
        )
        st.caption(f"Draw probability: {p_draw:.1%}")

# ---- Methodology tab --------------------------------------------------------
with tab_method:
    method_html = "".join([
        '<div class="method-list">',
        ui.method_row("01", "Data", "49,520 international matches, 1872&ndash;2026"),
        ui.method_row("02", "Elo ratings", "Team strength, updated match by match"),
        ui.method_row("03", "ML model", f"{art['model_name']}, selected by log loss"),
        ui.method_row("04", "Simulation", f"{art['n_sims']:,} Monte Carlo tournament runs"),
        '</div>',
    ])
    st.markdown(method_html, unsafe_allow_html=True)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    st.caption("Model comparison (lower log loss = better-calibrated probabilities):")
    import pandas as pd
    metrics_df = pd.DataFrame(art["model_metrics"])
    metrics_df["accuracy"] = metrics_df["accuracy"].map(lambda v: f"{v:.1%}")
    metrics_df["log_loss"] = metrics_df["log_loss"].map(lambda v: f"{v:.3f}")
    st.dataframe(metrics_df, use_container_width=True)

    st.caption("Known simplifications: group tiebreaks ignore goal difference; "
               "knockout bracket is approximated rather than FIFA's fixed slots; "
               "squad-level info (injuries, lineups) is invisible to the model.")
