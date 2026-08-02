
"""
Coin Change Solver — Streamlit Application
==========================================
Compares Greedy, Dynamic Programming (Bottom-Up), and Recursive (Brute-Force)
approaches for the classic Coin Change problem.

Run:
    pip install -r requirements.txt
    streamlit run app.py
"""

import streamlit as st
import time
import math
import pandas as pd


# ──────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Coin Change Solver",
    page_icon="🪙",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ──────────────────────────────────────────────
# CUSTOM CSS  ·  Industrial / Utility aesthetic
# ──────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');

:root {
    --bg:        #0d0f14;
    --panel:     #13161e;
    --border:    #252932;
    --accent:    #f0c040;
    --accent2:   #4af0a0;
    --danger:    #f05050;
    --text:      #e8eaf0;
    --muted:     #6b7280;
    --radius:    6px;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif;
}

[data-testid="stHeader"] { background: transparent !important; }

/* ── Typography ── */
h1, h2, h3 { font-family: 'Syne', sans-serif; font-weight: 800; }
code, pre, .mono { font-family: 'Space Mono', monospace; }

/* ── Main title ── */
.main-title {
    font-size: 2.8rem;
    font-weight: 800;
    letter-spacing: -1px;
    color: var(--accent);
    line-height: 1;
    margin-bottom: 4px;
}
.main-subtitle {
    font-size: 0.95rem;
    color: var(--muted);
    font-family: 'Space Mono', monospace;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 2rem;
}

/* ── Panels ── */
.panel {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
}
.panel-title {
    font-size: 0.7rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 1rem;
    font-family: 'Space Mono', monospace;
}

/* ── Result cards ── */
.result-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.2rem 1.4rem;
    height: 100%;
}
.result-card.success { border-color: var(--accent2); }
.result-card.fail    { border-color: var(--danger); }
.result-card.warn    { border-color: var(--accent); }

.algo-label {
    font-size: 0.65rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted);
    font-family: 'Space Mono', monospace;
    margin-bottom: 6px;
}
.algo-name {
    font-size: 1.05rem;
    font-weight: 700;
    margin-bottom: 12px;
}
.big-number {
    font-size: 3rem;
    font-weight: 800;
    font-family: 'Space Mono', monospace;
    line-height: 1;
    color: var(--accent2);
}
.big-number.fail { color: var(--danger); }
.big-number.warn { color: var(--accent); }

.coins-used {
    display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px;
}
.coin-chip {
    background: #1e2230;
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 3px 10px;
    font-family: 'Space Mono', monospace;
    font-size: 0.85rem;
    color: var(--accent);
}
.time-badge {
    display: inline-block;
    background: #1a1d28;
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 2px 8px;
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    color: var(--muted);
    margin-top: 10px;
}
.alert-box {
    background: rgba(240,80,80,0.08);
    border: 1px solid var(--danger);
    border-radius: var(--radius);
    padding: 10px 14px;
    color: var(--danger);
    font-size: 0.88rem;
    margin-top: 8px;
}
.info-box {
    background: rgba(240,192,64,0.07);
    border: 1px solid var(--accent);
    border-radius: var(--radius);
    padding: 10px 14px;
    color: var(--accent);
    font-size: 0.88rem;
    margin-top: 8px;
}

/* ── Table ── */
.comp-table {
    width: 100%;
    border-collapse: collapse;
    font-family: 'Space Mono', monospace;
    font-size: 0.82rem;
}
.comp-table th {
    border-bottom: 2px solid var(--border);
    padding: 8px 14px;
    text-align: left;
    color: var(--muted);
    letter-spacing: 2px;
    font-size: 0.65rem;
    text-transform: uppercase;
}
.comp-table td {
    padding: 9px 14px;
    border-bottom: 1px solid var(--border);
    color: var(--text);
}
.comp-table tr:last-child td { border-bottom: none; }
.comp-table .best { color: var(--accent2); font-weight: 700; }
.comp-table .fail-cell { color: var(--danger); }
.comp-table .warn-cell { color: var(--accent); }

/* ── DP Table ── */
.dp-scroll { overflow-x: auto; padding-bottom: 6px; }
.dp-tbl {
    border-collapse: collapse;
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
}
.dp-tbl th, .dp-tbl td {
    border: 1px solid var(--border);
    padding: 5px 10px;
    text-align: center;
    min-width: 36px;
}
.dp-tbl th { background: #1a1d28; color: var(--muted); }
.dp-tbl td { background: var(--panel); }
.dp-tbl td.inf-cell { color: #333; }
.dp-tbl td.target-cell { background: rgba(240,192,64,0.15); color: var(--accent); font-weight: 700; }

/* ── Streamlit widget overrides ── */
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input {
    background: #1a1d28 !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: var(--radius) !important;
    font-family: 'Space Mono', monospace !important;
}
div[data-testid="stSelectbox"] > div > div {
    background: #1a1d28 !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: var(--radius) !important;
}
div[data-testid="stRadio"] label { color: var(--text) !important; }

button[kind="primary"], button[kind="secondaryFormSubmit"] {
    background: var(--accent) !important;
    color: #000 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: var(--radius) !important;
    letter-spacing: 1px !important;
}
button[kind="primary"]:hover { filter: brightness(1.1) !important; }

div[data-testid="stExpander"] {
    background: var(--panel) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius) !important;
}

label { color: var(--muted) !important; font-size: 0.82rem; letter-spacing: 1px; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════
#  ALGORITHM IMPLEMENTATIONS
# ══════════════════════════════════════════════

# ── 1. Greedy ─────────────────────────────────
def greedy_coin_change(coins: list[int], amount: int) -> dict:
    """
    Greedy approach: always pick the largest coin that fits.
    Not always optimal, but fast — O(n log n + amount/min_coin).
    Returns dict with count, coins_used, and success flag.
    """
    sorted_coins = sorted(coins, reverse=True)  # largest first
    remaining = amount
    coins_used = []

    for coin in sorted_coins:
        while remaining >= coin:
            remaining -= coin
            coins_used.append(coin)

    if remaining == 0:
        return {"success": True, "count": len(coins_used), "coins_used": coins_used}
    else:
        return {"success": False, "count": -1, "coins_used": []}


# ── 2. Dynamic Programming (Bottom-Up) ────────
def dp_coin_change(coins: list[int], amount: int) -> dict:
    """
    Bottom-up DP approach.
    dp[i]     = min coins needed for amount i
    parent[i] = last coin used to reach amount i  (for reconstruction)
    Time: O(amount × len(coins))   Space: O(amount)
    """
    INF = float('inf')
    dp = [INF] * (amount + 1)
    parent = [-1] * (amount + 1)
    dp[0] = 0  # base case: 0 coins needed for amount 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                parent[i] = coin   # record which coin improved this sub-problem

    if dp[amount] == INF:
        return {"success": False, "count": -1, "coins_used": [], "dp_table": dp, "parent_table": parent}

    # Reconstruct coin list via parent array
    coins_used = []
    cur = amount
    while cur > 0:
        coins_used.append(parent[cur])
        cur -= parent[cur]

    return {"success": True, "count": dp[amount], "coins_used": coins_used, "dp_table": dp, "parent_table": parent}


# ── 3. Recursion (Brute-Force with memo) ──────
def recursive_coin_change(coins: list[int], amount: int) -> dict:
    """
    Recursive brute-force with memoisation to avoid TLE.
    Tries every coin at each step — exponential without memo.
    Returns minimum coin count only (no coin reconstruction).
    """
    memo: dict[int, int] = {}

    def _solve(remaining: int) -> int:
        if remaining == 0:
            return 0
        if remaining < 0:
            return math.inf
        if remaining in memo:
            return memo[remaining]

        best = math.inf
        for coin in coins:
            sub = _solve(remaining - coin)
            if sub != math.inf:
                best = min(best, sub + 1)

        memo[remaining] = best
        return best

    result = _solve(amount)
    if result == math.inf:
        return {"success": False, "count": -1}
    return {"success": True, "count": result}


# ──────────────────────────────────────────────
# HELPER: run algorithm and time it
# ──────────────────────────────────────────────
def timed_run(func, coins, amount):
    start = time.perf_counter()
    result = func(coins, amount)
    elapsed = time.perf_counter() - start
    result["time_ms"] = elapsed * 1000
    return result


# ──────────────────────────────────────────────
# HELPER: render one result card (HTML)
# ──────────────────────────────────────────────
def render_card(label: str, name: str, result: dict, show_coins: bool = True):
    # Determine card border colour based on outcome
    if result["success"]:
        border_color = "#4af0a0"
        num_color    = "#4af0a0"
        big_num      = str(result["count"])
    else:
        border_color = "#f05050"
        num_color    = "#f05050"
        big_num      = "✗"

    # ── Coins-used chips ──────────────────────
    coins_html = ""
    if show_coins and result["success"] and result.get("coins_used"):
        from collections import Counter
        freq = Counter(result["coins_used"])
        chips = "".join(
            '<span style="background:#1e2230;border:1px solid #252932;border-radius:4px;'
            f'padding:3px 10px;font-family:\'Space Mono\',monospace;font-size:0.85rem;'
            f'color:#f0c040;">\u00d7{v} of {k}</span>'
            for k, v in sorted(freq.items(), reverse=True)
        )
        coins_html = (
            '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;">'
            f'{chips}</div>'
        )

    elif show_coins and result["success"] and not result.get("coins_used"):
        coins_html = (
            '<div style="color:#6b7280;font-size:0.8rem;margin-top:8px;'
            'font-family:\'Space Mono\',monospace;">Coin breakdown not tracked for recursion.</div>'
        )

    # ── No-solution alert ─────────────────────
    status_msg = ""
    if not result["success"]:
        status_msg = (
            '<div style="background:rgba(240,80,80,0.08);border:1px solid #f05050;'
            'border-radius:6px;padding:10px 14px;color:#f05050;font-size:0.88rem;'
            'margin-top:8px;">No solution exists for this input.</div>'
        )

    # ── Execution time badge ──────────────────
    time_badge = (
        '<div style="display:inline-block;background:#1a1d28;border:1px solid #252932;'
        'border-radius:4px;padding:2px 8px;font-family:\'Space Mono\',monospace;'
        f'font-size:0.72rem;color:#6b7280;margin-top:10px;">&#9201; {result["time_ms"]:.4f} ms</div>'
    )

    html = (
        f'<div style="background:#13161e;border:1px solid {border_color};'
        'border-radius:6px;padding:1.2rem 1.4rem;">'
        f'<div style="font-size:0.65rem;letter-spacing:3px;text-transform:uppercase;'
        f'color:#6b7280;font-family:\'Space Mono\',monospace;margin-bottom:6px;">{label}</div>'
        f'<div style="font-size:1.05rem;font-weight:700;margin-bottom:12px;color:#e8eaf0;">{name}</div>'
        f'<div style="font-size:3rem;font-weight:800;font-family:\'Space Mono\',monospace;'
        f'line-height:1;color:{num_color};">{big_num}</div>'
        '<div style="color:#6b7280;font-size:0.78rem;margin-top:4px;">coins minimum</div>'
        f'{coins_html}{status_msg}{time_badge}'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


# ──────────────────────────────────────────────
# HELPER: render DP table
# ──────────────────────────────────────────────
def render_dp_table(dp_result: dict, amount: int):
    """
    Renders the DP table in notebook style:
      Row 1 — i (amount index)
      Row 2 — dp[i] (minimum coins for that amount)
      Row 3 — coin used (the coin that achieved dp[i])
    Optimal traceback path is highlighted in green, target cell in gold.
    """
    if not dp_result.get("dp_table"):
        return

    dp_arr  = dp_result["dp_table"]
    par_arr = dp_result.get("parent_table", [])
    INF     = float("inf")

    show_up_to = min(amount, 30)
    truncated  = amount > 30
    CELL_W     = 48

    # Rebuild traceback path indices for highlighting
    path_set = set()
    if dp_arr[amount] != INF and par_arr:
        cur = amount
        while 0 < cur <= show_up_to:
            path_set.add(cur)
            c = par_arr[cur] if cur < len(par_arr) else 0
            if c <= 0:
                break
            cur -= c
        path_set.add(0)

    idx_cells = val_cells = coin_cells = ""

    for i in range(show_up_to + 1):
        is_target = (i == amount and not truncated)
        is_path   = (i in path_set)
        val  = dp_arr[i]
        coin = par_arr[i] if par_arr and i < len(par_arr) else -1

        # Row 1 — index
        if is_target:
            ib, ic, ibr = "#2a2200", "#f0c040", "#f0c040"
        elif is_path:
            ib, ic, ibr = "#0d2218", "#4af0a0", "#1a3a28"
        else:
            ib, ic, ibr = "#1a1d28", "#6b7280", "#252932"
        idx_cells += (
            f'<td style="background:{ib};color:{ic};border:1px solid {ibr};'
            f'padding:6px 4px;text-align:center;width:{CELL_W}px;min-width:{CELL_W}px;'
            f'font-family:\'Space Mono\',monospace;font-size:0.75rem;">{i}</td>'
        )

        # Row 2 — dp value
        if val == INF:
            vt, vb, vc, vbr = "\u221e", "#13161e", "#2a2f3a", "#252932"
        elif is_target:
            vt, vb, vc, vbr = str(int(val)), "rgba(240,192,64,0.18)", "#f0c040", "#f0c040"
        elif is_path:
            vt, vb, vc, vbr = str(int(val)), "rgba(74,240,160,0.10)", "#4af0a0", "#1a3a28"
        else:
            vt, vb, vc, vbr = str(int(val)), "#13161e", "#e8eaf0", "#252932"
        val_cells += (
            f'<td style="background:{vb};color:{vc};border:1px solid {vbr};'
            f'padding:10px 4px;text-align:center;width:{CELL_W}px;min-width:{CELL_W}px;'
            f'font-family:\'Space Mono\',monospace;font-size:0.95rem;font-weight:700;">{vt}</td>'
        )

        # Row 3 — coin used
        if i == 0:
            ct, cb, cc, cbr = "\u2014", "#13161e", "#3a3f4a", "#252932"
        elif coin > 0 and is_path:
            ct, cb, cc, cbr = f"+{coin}", "rgba(74,240,160,0.07)", "#4af0a0", "#1a3a28"
        elif coin > 0:
            ct, cb, cc, cbr = f"+{coin}", "#13161e", "#6b7280", "#252932"
        else:
            ct, cb, cc, cbr = "\u221e", "#13161e", "#2a2f3a", "#252932"
        coin_cells += (
            f'<td style="background:{cb};color:{cc};border:1px solid {cbr};'
            f'padding:6px 4px;text-align:center;width:{CELL_W}px;min-width:{CELL_W}px;'
            f'font-family:\'Space Mono\',monospace;font-size:0.75rem;">{ct}</td>'
        )

    lbl = (
        "background:#1a1d28;color:#6b7280;border:1px solid #252932;"
        "padding:6px 14px;text-align:right;font-family:\'Space Mono\',monospace;"
        "font-size:0.65rem;letter-spacing:2px;text-transform:uppercase;white-space:nowrap;"
    )

    table_html = (
        '<table style="border-collapse:collapse;">'
        f'<tr><td style="{lbl}">i (amount)</td>{idx_cells}</tr>'
        f'<tr><td style="{lbl}">dp[ i ]</td>{val_cells}</tr>'
        f'<tr><td style="{lbl}">coin used</td>{coin_cells}</tr>'
        '</table>'
    )

    # Traceback steps
    traceback_html = ""
    if dp_arr[amount] != INF and par_arr:
        steps = []
        cur = amount
        while cur > 0:
            c = par_arr[cur] if cur < len(par_arr) else 0
            if c <= 0:
                break
            steps.append(
                f'dp[{cur}] \u2192 dp[{cur - c}]  (subtract coin {c})'
            )
            cur -= c
        traceback_html = (
            '<div style="margin-top:1rem;padding:0.8rem 1rem;background:#0d1a12;'
            'border:1px solid #1a3a28;border-radius:6px;">'
            '<div style="font-size:0.65rem;letter-spacing:3px;text-transform:uppercase;'
            'color:#4af0a0;font-family:\'Space Mono\',monospace;margin-bottom:6px;">Traceback</div>'
            + "".join(
                f'<div style="font-family:\'Space Mono\',monospace;font-size:0.78rem;'
                f'color:#6b7280;padding:2px 0;">{s}</div>'
                for s in steps
            )
            + '</div>'
        )

    # Legend
    legend_html = (
        '<div style="display:flex;gap:16px;margin-bottom:10px;flex-wrap:wrap;">'
        '<span style="font-family:\'Space Mono\',monospace;font-size:0.7rem;">'
        '<span style="display:inline-block;width:10px;height:10px;background:rgba(240,192,64,0.4);'
        'border:1px solid #f0c040;border-radius:2px;margin-right:4px;vertical-align:middle;"></span>'
        '<span style="color:#6b7280;">Target</span></span>'
        '<span style="font-family:\'Space Mono\',monospace;font-size:0.7rem;">'
        '<span style="display:inline-block;width:10px;height:10px;background:rgba(74,240,160,0.2);'
        'border:1px solid #1a3a28;border-radius:2px;margin-right:4px;vertical-align:middle;"></span>'
        '<span style="color:#6b7280;">Optimal path</span></span>'
        '<span style="font-family:\'Space Mono\',monospace;font-size:0.7rem;">'
        '<span style="color:#2a2f3a;margin-right:4px;">\u221e</span>'
        '<span style="color:#6b7280;">Unreachable</span></span>'
        '</div>'
    )

    note = ""
    if truncated:
        tv  = dp_arr[amount]
        tst = "\u221e (no solution)" if tv == INF else str(int(tv))
        note = (
            f'<div style="color:#6b7280;font-size:0.76rem;font-family:\'Space Mono\',monospace;margin-top:8px;">'
            f'Showing dp[0]\u2013dp[30] of dp[0]\u2013dp[{amount}].  '
            f'<span style="color:#f0c040;font-weight:700;">dp[{amount}] = {tst}</span> (actual target)</div>'
        )

    html = (
        '<div style="background:#13161e;border:1px solid #252932;border-radius:6px;'
        'padding:1.4rem 1.6rem;margin-top:1rem;">'
        '<div style="font-size:0.7rem;letter-spacing:3px;text-transform:uppercase;color:#6b7280;'
        'font-family:\'Space Mono\',monospace;margin-bottom:4px;">DP TABLE</div>'
        '<div style="font-size:0.78rem;color:#3a4050;font-family:\'Space Mono\',monospace;'
        'margin-bottom:1rem;">dp[i] = minimum coins needed to make amount i</div>'
        + legend_html
        + '<div style="overflow-x:auto;">' + table_html + '</div>'
        + note
        + traceback_html
        + '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)



# ══════════════════════════════════════════════
#  MAIN UI
# ══════════════════════════════════════════════

st.markdown('<div class="main-title">🪙 Coin Change Solver</div>', unsafe_allow_html=True)
st.markdown('<div class="main-subtitle">Algorithm Comparison · Greedy vs DP vs Recursion</div>', unsafe_allow_html=True)

# ── Input panel ───────────────────────────────
st.markdown('<div class="panel"><div class="panel-title">Input Parameters</div>', unsafe_allow_html=True)

col_a, col_b, col_c = st.columns([3, 2, 2])

with col_a:
    coins_input = st.text_input(
        "Coin Denominations",
        value="1, 5, 10, 25",
        placeholder="e.g.  1, 2, 5  or  1,5,10,25",
        help="Enter coin values separated by commas."
    )

with col_b:
    amount_input = st.number_input(
        "Target Amount",
        min_value=1, max_value=10_000,
        value=41,
        step=1,
        help="Integer amount you want to make change for."
    )

with col_c:
    algo_choice = st.selectbox(
        "Algorithm",
        ["All Three", "Greedy", "Dynamic Programming", "Recursion"],
        index=0
    )

show_dp_table = st.checkbox("Show DP Table", value=False) if algo_choice == "Dynamic Programming" else False
st.markdown('</div>', unsafe_allow_html=True)

solve_btn = st.button("⚙ Solve", type="primary", use_container_width=True)

# ── Validation & Solve ────────────────────────
if solve_btn:
    # Input validation
    errors = []

    try:
        raw = [x.strip() for x in coins_input.split(",") if x.strip()]
        if not raw:
            errors.append("Coin denominations cannot be empty.")
        else:
            coins = [int(x) for x in raw]
            if any(c <= 0 for c in coins):
                errors.append("All coin denominations must be positive integers.")
            coins = list(set(coins))   # deduplicate
    except ValueError:
        errors.append("Coin denominations must be integers (e.g. 1, 5, 10, 25).")
        coins = []

    amount = int(amount_input)
    if amount <= 0:
        errors.append("Target amount must be a positive integer.")

    if errors:
        for e in errors:
            st.markdown(
                f'<div style="background:rgba(240,80,80,0.08);border:1px solid #f05050;'
                f'border-radius:6px;padding:10px 14px;color:#f05050;font-size:0.88rem;">'
                f'🚫 {e}</div>',
                unsafe_allow_html=True
            )
        st.stop()

    # ── Run algorithms ────────────────────────
    greedy_res = timed_run(greedy_coin_change, coins, amount)
    dp_res     = timed_run(dp_coin_change,     coins, amount)
    rec_res    = timed_run(recursive_coin_change, coins, amount)

    st.markdown('<div style="height:1rem"></div>', unsafe_allow_html=True)

    # ── Results header ─────────────────────────
    st.markdown(f"""
    <div class="panel-title" style="margin-bottom:0.5rem;">
        Results  ·  Coins: [{', '.join(str(c) for c in sorted(coins))}]  ·  Amount: {amount}
    </div>""", unsafe_allow_html=True)

    # ── Display cards based on selection ──────
    if algo_choice == "All Three":
        c1, c2, c3 = st.columns(3)
        with c1:
            render_card("01 / Greedy", "Greedy", greedy_res)
        with c2:
            render_card("02 / DP", "Dynamic Programming", dp_res)
        with c3:
            render_card("03 / Recursion", "Recursion (Brute-Force)", rec_res, show_coins=False)

    elif algo_choice == "Greedy":
        col, _ = st.columns([1, 2])
        with col:
            render_card("Greedy Algorithm", "Greedy", greedy_res)

    elif algo_choice == "Dynamic Programming":
        col, _ = st.columns([1, 2])
        with col:
            render_card("Dynamic Programming", "DP (Bottom-Up)", dp_res)

    elif algo_choice == "Recursion":
        col, _ = st.columns([1, 2])
        with col:
            render_card("Recursive / Brute-Force", "Recursion", rec_res, show_coins=False)

    # ── DP Table (only for Dynamic Programming) ──
    if algo_choice == "Dynamic Programming" and show_dp_table:
        render_dp_table(dp_res, amount)