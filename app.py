import random
import time
import streamlit as st

st.set_page_config(
    page_title="AlgoScope | Live Sorting Terminal",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- Dark Metropolitan Trading Theme (Black / Green / Red) ---
st.markdown(
    """
    <style>
    /* Global Dark Obsidian Canvas */
    .stApp {
        background-color: #07090D;
        color: #E5E7EB;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Hide default Streamlit clutter for a clean app feel */
    #MainMenu, footer, header {visibility: hidden;}
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 1150px;
    }

    /* Header Banner */
    .terminal-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 10px;
        border-bottom: 1px solid #1C2331;
        padding-bottom: 14px;
        margin-bottom: 18px;
    }
    .brand-title {
        font-size: 1.65rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #F9FAFB;
        margin: 0;
    }
    .brand-title span {
        color: #00E676;
    }
    .brand-sub {
        color: #9CA3AF;
        font-size: 0.9rem;
        margin: 4px 0 0 0;
    }
    .live-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(0, 230, 118, 0.1);
        border: 1px solid rgba(0, 230, 118, 0.35);
        color: #00E676;
        padding: 5px 12px;
        border-radius: 999px;
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.8px;
    }
    .live-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #00E676;
        box-shadow: 0 0 8px #00E676;
    }

    /* Info Strip */
    .algo-strip {
        background: #0E121A;
        border: 1px solid #1C2331;
        border-left: 3px solid #00E676;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 14px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
        font-size: 0.88rem;
    }
    .algo-desc { color: #D1D5DB; }
    .algo-badge {
        font-family: 'Consolas', monospace;
        background: #161D29;
        color: #00E676;
        border: 1px solid #263244;
        padding: 3px 9px;
        border-radius: 5px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* Trading Chart Stage */
    .chart-card {
        background: #0B0F16;
        border: 1px solid #1C2331;
        border-radius: 12px;
        padding: 16px 14px 12px 14px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
        margin-bottom: 14px;
    }
    .chart-stage {
        height: 300px;
        display: flex;
        align-items: flex-end;
        gap: 3px;
        padding: 10px 4px 0 4px;
        background-image: repeating-linear-gradient(
            to top,
            rgba(255, 255, 255, 0.04) 0px,
            rgba(255, 255, 255, 0.04) 1px,
            transparent 1px,
            transparent 50px
        );
        border-bottom: 1px solid #263244;
    }
    .bar {
        flex: 1;
        border-radius: 3px 3px 0 0;
        min-width: 3px;
    }
    .bar-idle {
        background: linear-gradient(180deg, #166534 0%, #052E16 100%);
        border-top: 2px solid #22C55E;
    }
    .bar-active {
        background: linear-gradient(180deg, #FF3B5C 0%, #881337 100%);
        border-top: 2px solid #FF8FA3;
        box-shadow: 0 0 12px rgba(255, 59, 92, 0.55);
    }
    .bar-done {
        background: linear-gradient(180deg, #00E676 0%, #065F46 100%);
        border-top: 2px solid #A7F3D0;
        box-shadow: 0 0 8px rgba(0, 230, 118, 0.35);
    }

    .chart-legend {
        display: flex;
        justify-content: flex-end;
        gap: 16px;
        margin-top: 10px;
        font-size: 0.76rem;
        color: #9CA3AF;
        font-family: 'Consolas', monospace;
    }
    .dot-idle { color: #22C55E; }
    .dot-active { color: #FF3B5C; }
    .dot-done { color: #00E676; }

    /* KPI Ticker Cards */
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 10px;
        margin-bottom: 18px;
    }
    .kpi-card {
        background: #0E121A;
        border: 1px solid #1C2331;
        border-radius: 10px;
        padding: 12px 14px;
    }
    .kpi-label {
        font-size: 0.72rem;
        color: #9CA3AF;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        font-family: 'Consolas', monospace;
    }
    .kpi-val {
        font-size: 1.45rem;
        font-weight: 700;
        font-family: 'Consolas', monospace;
        margin-top: 4px;
        color: #F9FAFB;
    }
    .kpi-green { color: #00E676; }
    .kpi-red { color: #FF3B5C; }

    /* Styled Buttons */
    div.stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: 700;
        border: 1px solid #263244;
        background-color: #111827;
        color: #F3F4F6;
        padding: 0.55rem 0.9rem;
        transition: all 0.15s ease;
    }
    div.stButton > button:hover {
        border-color: #00E676;
        color: #00E676;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #00C853 0%, #00E676 100%);
        color: #04120A;
        border: none;
    }
    div.stButton > button[kind="primary"]:hover {
        filter: brightness(1.08);
        color: #04120A;
    }

    /* Dark Benchmark Leaderboard Table */
    .bench-wrap {
        background: #0E121A;
        border: 1px solid #1C2331;
        border-radius: 10px;
        padding: 14px;
        overflow-x: auto;
        margin-top: 10px;
    }
    .bench-table {
        width: 100%;
        border-collapse: collapse;
        font-family: 'Consolas', monospace;
        font-size: 0.86rem;
    }
    .bench-table th {
        text-align: left;
        color: #9CA3AF;
        font-size: 0.75rem;
        text-transform: uppercase;
        border-bottom: 1px solid #1F2937;
        padding: 8px 10px;
    }
    .bench-table td {
        padding: 9px 10px;
        border-bottom: 1px solid #141A24;
        color: #E5E7EB;
    }
    .bench-table tr:first-child td {
        color: #00E676;
        font-weight: 700;
    }

    /* Mobile Optimization */
    @media (max-width: 640px) {
        .chart-stage { height: 210px; gap: 2px; }
        .brand-title { font-size: 1.35rem; }
        .kpi-val { font-size: 1.15rem; }
        .kpi-card { padding: 9px 10px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --- Core Python Sorting Generators ---
def quick_sort(arr):
    comps, swaps = [0], [0]

    def _partition(low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            comps[0] += 1
            if arr[j] < pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                swaps[0] += 1
                yield arr, (i, j, high), comps[0], swaps[0]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        swaps[0] += 1
        yield arr, (i + 1, high), comps[0], swaps[0]
        return i + 1

    def _qs(low, high):
        if low < high:
            gen = _partition(low, high)
            while True:
                try:
                    yield next(gen)
                except StopIteration as e:
                    pi = e.value
                    break
            yield from _qs(low, pi - 1)
            yield from _qs(pi + 1, high)

    yield from _qs(0, len(arr) - 1)
    yield arr, (), comps[0], swaps[0]


def merge_sort(arr):
    comps, swaps = [0], [0]

    def _merge(left, mid, right):
        L, R = arr[left : mid + 1], arr[mid + 1 : right + 1]
        i = j = 0
        k = left
        while i < len(L) and j < len(R):
            comps[0] += 1
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            swaps[0] += 1
            yield arr, (k,), comps[0], swaps[0]
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            swaps[0] += 1
            yield arr, (k,), comps[0], swaps[0]
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            swaps[0] += 1
            yield arr, (k,), comps[0], swaps[0]
            k += 1

    def _ms(left, right):
        if left < right:
            mid = (left + right) // 2
            yield from _ms(left, mid)
            yield from _ms(mid + 1, right)
            yield from _merge(left, mid, right)

    yield from _ms(0, len(arr) - 1)
    yield arr, (), comps[0], swaps[0]


def insertion_sort(arr):
    comps = swaps = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                swaps += 1
                yield arr, (j, j + 1), comps, swaps
                j -= 1
            else:
                break
        arr[j + 1] = key
        yield arr, (j + 1,), comps, swaps
    yield arr, (), comps, swaps


def selection_sort(arr):
    comps = swaps = 0
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comps += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
                yield arr, (i, min_idx), comps, swaps
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1
            yield arr, (i, min_idx), comps, swaps
    yield arr, (), comps, swaps


def bubble_sort(arr):
    comps = swaps = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            comps += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                yield arr, (j, j + 1), comps, swaps
    yield arr, (), comps, swaps


ALGORITHMS = {
    "Quick Sort": (quick_sort, "O(n log n)", "Picks a pivot and partitions smaller values left, larger right."),
    "Merge Sort": (merge_sort, "O(n log n)", "Splits the data in half recursively and merges sorted halves."),
    "Insertion Sort": (insertion_sort, "O(n²)", "Slides each bar into its exact spot, like sorting cards."),
    "Selection Sort": (selection_sort, "O(n²)", "Scans for the smallest remaining bar and locks it in front."),
    "Bubble Sort": (bubble_sort, "O(n²)", "Repeatedly swaps neighboring bars until the tallest float right."),
}


def make_data(size, pattern):
    if pattern == "Reversed":
        return [int(10 + (90 * i / max(1, size - 1))) for i in range(size - 1, -1, -1)]
    if pattern == "Nearly Sorted":
        arr = [int(10 + (90 * i / max(1, size - 1))) for i in range(size)]
        for _ in range(max(2, size // 6)):
            a, b = random.sample(range(size), 2)
            arr[a], arr[b] = arr[b], arr[a]
        return arr
    return [random.randint(8, 100) for _ in range(size)]


def render_chart(placeholder, arr, active=(), done=False):
    bars_html = []
    for idx, val in enumerate(arr):
        if done:
            cls = "bar bar-done"
        elif idx in active:
            cls = "bar bar-active"
        else:
            cls = "bar bar-idle"
        bars_html.append(f'<div class="{cls}" style="height:{val}%;"></div>')

    html = f"""
    <div class="chart-card">
        <div class="chart-stage">{''.join(bars_html)}</div>
        <div class="chart-legend">
            <span><span class="dot-idle">■</span> Unsorted</span>
            <span><span class="dot-active">■</span> Active Swap</span>
            <span><span class="dot-done">■</span> Sorted</span>
        </div>
    </div>
    """
    placeholder.markdown(html, unsafe_allow_html=True)


def render_kpis(placeholder, comps, swaps, elapsed):
    placeholder.markdown(
        f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Comparisons</div>
                <div class="kpi-val">{comps:,}</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Swaps / Writes</div>
                <div class="kpi-val kpi-red">{swaps:,}</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Elapsed Time</div>
                <div class="kpi-val kpi-green">{elapsed:.2f}s</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# --- Header ---
st.markdown(
    """
    <div class="terminal-header">
        <div>
            <p class="brand-title">⚡ ALGO<span>SCOPE</span></p>
            <p class="brand-sub">Live sorting visualizer &amp; speed benchmark — pick an algorithm and hit Run.</p>
        </div>
        <div class="live-pill"><span class="live-dot"></span>LIVE ENGINE</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Compact Mobile-Friendly Controls ---
c1, c2, c3, c4 = st.columns([2, 1.5, 1.5, 1.5])
with c1:
    algo_name = st.selectbox("Algorithm", list(ALGORITHMS.keys()))
with c2:
    pattern = st.selectbox("Data Pattern", ["Random", "Nearly Sorted", "Reversed"])
with c3:
    array_size = st.slider("Bars", min_value=12, max_value=55, value=30)
with c4:
    speed_ms = st.slider("Delay (ms)", min_value=1, max_value=80, value=18)

# Sync session data
if (
    "data" not in st.session_state
    or len(st.session_state.data) != array_size
    or st.session_state.get("pattern") != pattern
):
    st.session_state.data = make_data(array_size, pattern)
    st.session_state.pattern = pattern

# Action Buttons
b1, b2, b3 = st.columns([2, 1.2, 1.5])
with b1:
    run_btn = st.button("▶ Run Live Sort", type="primary")
with b2:
    if st.button("↻ New Data"):
        st.session_state.data = make_data(array_size, pattern)
with b3:
    bench_btn = st.button("⚡ Race All (Benchmark)")

# Short & Sweet Algorithm Info Strip
fn, complexity, desc = ALGORITHMS[algo_name]
st.markdown(
    f"""
    <div class="algo-strip">
        <span class="algo-desc"><strong>{algo_name}:</strong> {desc}</span>
        <span class="algo-badge">Avg: {complexity}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Main Stage & Tickers ---
chart_slot = st.empty()
kpi_slot = st.empty()

if run_btn:
    arr_copy = list(st.session_state.data)
    t0 = time.perf_counter()
    final_comps = final_swaps = 0
    for state, active, comps, swaps in fn(arr_copy):
        final_comps, final_swaps = comps, swaps
        render_chart(chart_slot, state, active=active, done=False)
        render_kpis(kpi_slot, comps, swaps, time.perf_counter() - t0)
        time.sleep(speed_ms / 1000.0)
    render_chart(chart_slot, arr_copy, done=True)
    render_kpis(kpi_slot, final_comps, final_swaps, time.perf_counter() - t0)
else:
    render_chart(chart_slot, st.session_state.data)
    render_kpis(kpi_slot, 0, 0, 0.0)

# --- Race All Benchmark Leaderboard ---
if bench_btn:
    results = []
    for name, (algo_fn, comp_str, _) in ALGORITHMS.items():
        arr_copy = list(st.session_state.data)
        t0 = time.perf_counter()
        comps = swaps = 0
        for _, _, comps, swaps in algo_fn(arr_copy):
            pass
        ms = (time.perf_counter() - t0) * 1000
        results.append((name, comp_str, comps, swaps, ms))

    results.sort(key=lambda x: x[4])  # Fastest at the top

    rows_html = "".join(
        f"<tr><td>#{idx+1} {name}</td><td>{comp_str}</td><td>{comps:,}</td><td>{swaps:,}</td><td>{ms:.3f} ms</td></tr>"
        for idx, (name, comp_str, comps, swaps, ms) in enumerate(results)
    )

    st.markdown(
        f"""
        <div class="bench-wrap">
            <div style="font-weight:700; margin-bottom:8px; color:#F9FAFB;">
                🏁 Speed Leaderboard ({array_size} Bars · {pattern})
            </div>
            <table class="bench-table">
                <thead>
                    <tr>
                        <th>Algorithm</th>
                        <th>Complexity</th>
                        <th>Comparisons</th>
                        <th>Swaps</th>
                        <th>Time</th>
                    </tr>
                </thead>
                <tbody>{rows_html}</tbody>
            </table>
        </div>
        """,
        unsafe_allow_html=True,
    )
