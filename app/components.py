"""
Reusable HTML fragments, one function per visual component from the design
mockup. Each function returns a string; callers render it with
st.markdown(..., unsafe_allow_html=True).

Keeping these as small pure functions (not inlined in app.py) is what makes
the app maintainable -- change a component's markup once, it updates
everywhere it's used.

IMPORTANT: every function's HTML is passed through _flatten() before being
returned. Streamlit's markdown renderer treats any line indented 4+ spaces
as a code block (CommonMark rule), which silently turns real HTML into
literal displayed text the moment a template gets one indent level deeper
than the others (exactly what happened with group_card originally). Stripping
leading whitespace from every line removes that failure mode for good,
regardless of how the f-string is indented in the Python source.
"""


def _flatten(html: str) -> str:
    return "".join(line.strip() for line in html.strip().splitlines())


def market_card(eyebrow: str, title: str, team_a: str, pct_a: float, sub_a: str,
                 team_b: str, pct_b: float, sub_b: str) -> str:
    return _flatten(f"""
    <div class="market-card">
      <div class="market-eyebrow">{eyebrow}</div>
      <div class="market-title">{title}</div>
      <div class="market-outcomes">
        <div class="outcome yes">
          <div>
            <div class="outcome-name">{team_a}</div>
            <div class="outcome-sub">{sub_a}</div>
          </div>
          <div class="outcome-price">{pct_a:.0f}%</div>
        </div>
        <div class="outcome no">
          <div>
            <div class="outcome-name">{team_b}</div>
            <div class="outcome-sub">{sub_b}</div>
          </div>
          <div class="outcome-price">{pct_b:.0f}%</div>
        </div>
      </div>
    </div>
    """)


def odds_row(rank: int, name: str, pct: float, max_pct: float, status: str) -> str:
    bar_width = max(2, (pct / max_pct) * 100)
    chip_class = "up" if status == "FINAL" else "down"
    return _flatten(f"""
    <div class="odds-row">
      <div class="odds-rank">{rank}</div>
      <div class="odds-name">{name}</div>
      <div class="odds-bar-track"><div class="odds-bar-fill" style="width:{bar_width:.0f}%"></div></div>
      <div class="odds-pct-wrap">
        <span class="odds-chip {chip_class}">{status}</span>
        <div class="odds-pct">{pct:.1f}%</div>
      </div>
    </div>
    """)


def group_card(group_letter: str, rows: list[dict]) -> str:
    lines = "".join(f"""
        <div class="team-line {'advance' if r['advanced'] else 'out'}">
          <span><span class="rank-dot"></span>{r['team']}</span>
          <span class="pts">{r['pts']} pts</span>
        </div>""" for r in rows)
    return _flatten(f"""
    <div class="group-card">
      <div class="group-card-head"><div>Group {group_letter}</div><div class="status">FINAL</div></div>
      {lines}
    </div>
    """)


def method_row(num: str, label: str, desc: str) -> str:
    return _flatten(f"""
    <div class="method-row">
      <div class="method-num">{num}</div>
      <div class="method-label">{label}</div>
      <div class="method-desc">{desc}</div>
    </div>
    """)
