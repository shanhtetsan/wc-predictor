"""
Design tokens and global CSS for the app.

Kept separate from app.py and components.py so the visual language can be
changed in one place without touching layout or data logic.

Light/dark works by picking one of two hex palettes in Python and writing
its values into a single :root {...} block of CSS variables. Streamlit
reruns this whole script on every interaction, so switching the mode in
session_state and calling st.rerun() naturally re-emits the CSS with the
new palette -- no client-side JS or attribute-toggling needed.
components.py never references a color directly, only these variables, so
it never needs to know a theme exists at all.
"""

import streamlit as st

PALETTES = {
    "light": dict(
        ink="#0E1113", ink_sub="#6B7280", line="#E7E9EB",
        bg="#FFFFFF", bg_sub="#F7F8F9",
        yes="#0FA968", yes_bg="#E7F7EF",
        no="#E0393E", no_bg="#FDEBEC",
    ),
    "dark": dict(
        ink="#F3F6F1", ink_sub="#9BA3AE", line="#2A2E33",
        bg="#0E1113", bg_sub="#181B1F",
        yes="#2ECC8F", yes_bg="#12281F",
        no="#F0716D", no_bg="#2E1516",
    ),
}


def inject_global_css(mode: str = "light") -> None:
    assert mode in PALETTES, f"unknown theme mode: {mode}"
    p = PALETTES[mode]
    st.markdown(
        f"""
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
        <style>
            :root {{
                --ink: {p['ink']}; --ink-sub: {p['ink_sub']}; --line: {p['line']};
                --bg: {p['bg']}; --bg-sub: {p['bg_sub']};
                --yes: {p['yes']}; --yes-bg: {p['yes_bg']};
                --no: {p['no']}; --no-bg: {p['no_bg']};
            }}

            .stApp {{ background: var(--bg); }}
            html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; color: var(--ink); }}
            .block-container {{ max-width: 800px; padding-top: 4rem; }}

            .mono {{ font-family: 'IBM Plex Mono', monospace; }}

            button[data-baseweb="tab"] {{ font-size: 13px; font-weight: 500; color: var(--ink); }}
            div[data-baseweb="tab-highlight"] {{ background-color: var(--ink) !important; height: 2px !important; }}
            div[data-baseweb="tab-border"] {{ background-color: var(--line) !important; }}
 
            div[data-testid="stMetricValue"] {{ font-family: 'IBM Plex Mono', monospace; }}

            /* Streamlit's own text (tab labels, widget labels like "Team A",
               captions like "Pick any two teams...") is drawn by generic
               internal containers that ignore our :root variables unless
               forced -- otherwise it stays stuck at config.toml's static
               textColor, which goes invisible against a dark background. */
            [data-testid="stMarkdownContainer"] p,
            [data-testid="stMarkdownContainer"] {{ color: var(--ink) !important; }}
            [data-testid="stCaptionContainer"],
            [data-testid="stCaptionContainer"] p {{ color: var(--ink-sub) !important; }}
            [data-testid="stWidgetLabel"] p,
            [data-testid="stWidgetLabel"] label {{ color: var(--ink) !important; }}
            button[data-baseweb="tab"] p {{ color: inherit !important; }}

            .market-card {{ border: 1px solid var(--line); border-radius: 10px; padding: 18px 20px; margin-bottom: 8px; }}
            .market-eyebrow {{ font-size: 12px; color: var(--ink-sub); margin-bottom: 4px; }}
            .market-title {{ font-size: 17px; font-weight: 600; margin-bottom: 14px; color: var(--ink); }}
            .market-outcomes {{ display: flex; gap: 10px; }}
            .outcome {{
                flex: 1; border: 1px solid var(--line); border-radius: 8px; padding: 12px 14px;
                display: flex; justify-content: space-between; align-items: center;
            }}
            .outcome-name {{ font-size: 14px; font-weight: 500; color: var(--ink); }}
            .outcome-price {{ font-family: 'IBM Plex Mono', monospace; font-size: 20px; font-weight: 500; }}
            .outcome.yes .outcome-price {{ color: var(--yes); }}
            .outcome.no .outcome-price {{ color: var(--ink-sub); }}
            .outcome-sub {{ font-size: 11px; color: var(--ink-sub); font-family: 'IBM Plex Mono', monospace; }}

            .odds-row {{ display: flex; align-items: center; gap: 12px; padding: 11px 4px; border-bottom: 1px solid var(--line); }}
            .odds-rank {{ font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: var(--ink-sub); width: 16px; }}
            .odds-name {{ font-size: 14px; font-weight: 500; width: 110px; color: var(--ink); }}
            .odds-bar-track {{ flex: 1; height: 5px; background: var(--bg-sub); border-radius: 3px; overflow: hidden; }}
            .odds-bar-fill {{ height: 100%; background: var(--yes); border-radius: 3px; }}
            .odds-pct-wrap {{ display: flex; align-items: center; gap: 6px; width: 78px; justify-content: flex-end; }}
            .odds-pct {{ font-family: 'IBM Plex Mono', monospace; font-size: 13.5px; font-weight: 500; color: var(--ink); }}
            .odds-chip {{ font-size: 10px; font-family: 'IBM Plex Mono', monospace; padding: 1px 5px; border-radius: 4px; }}
            .odds-chip.up {{ color: var(--yes); background: var(--yes-bg); }}
            .odds-chip.down {{ color: var(--no); background: var(--no-bg); }}

            .group-card {{ border: 1px solid var(--line); border-radius: 8px; overflow: hidden; margin-bottom: 12px; }}
            .group-card-head {{ display: flex; justify-content: space-between; padding: 9px 12px; background: var(--bg-sub); font-size: 12px; font-weight: 600; color: var(--ink); }}
            .group-card-head .status {{ font-weight: 500; color: var(--ink-sub); font-family: 'IBM Plex Mono', monospace; font-size: 10.5px; }}
            .team-line {{ display: flex; justify-content: space-between; align-items: center; font-size: 13px; padding: 7px 12px; border-top: 1px solid var(--line); color: var(--ink); }}
            .team-line .rank-dot {{ width: 5px; height: 5px; border-radius: 50%; display: inline-block; margin-right: 7px; }}
            .team-line.advance .rank-dot {{ background: var(--yes); }}
            .team-line.out .rank-dot {{ background: var(--line); }}
            .team-line.out {{ color: var(--ink-sub); }}
            .team-line .pts {{ font-family: 'IBM Plex Mono', monospace; color: var(--ink-sub); font-size: 11.5px; }}

            .method-row {{ display: flex; gap: 12px; align-items: baseline; padding: 11px 14px; border-top: 1px solid var(--line); }}
            .method-row:first-child {{ border-top: none; }}
            .method-num {{ font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: var(--ink-sub); width: 16px; }}
            .method-label {{ font-size: 13.5px; font-weight: 500; width: 140px; color: var(--ink); }}
            .method-desc {{ font-size: 12.5px; color: var(--ink-sub); }}
            .method-list {{ border: 1px solid var(--line); border-radius: 8px; overflow: hidden; }}
        </style>
        """,
        unsafe_allow_html=True,
    )
