"""
LOCAL SERVICE FINDER - Streamlit website (v2, professional layout)
Needs service_finder.py in the SAME folder (it holds all the data structures).
Run:  python -m streamlit run app.py
"""

import html
import time
import random
import streamlit as st

from service_finder import (
    System, Provider, bubble_sort, insertion_sort,
    linear_search_by_name, binary_search_by_id,
)

st.set_page_config(page_title="Local Service Finder", layout="wide")

# =====================================================================
# STYLE: muted slate and navy, flat cards, no bright colours
# =====================================================================
st.markdown("""
<style>
html, body, [class*="css"] { font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif; color: #D4AF37; }
.block-container { max-width: 1120px; padding-top: 3.2rem; padding-bottom: 3rem; }
#MainMenu, footer { visibility: hidden; }
.stApp { background: #0A0A0A; }

/* top navigation bar */
header[data-testid="stHeader"] { background: #0A0A0A; border-bottom: 1px solid #3B3320; }

/* page header */
.page-head { margin: 0.4rem 0 1.6rem 0; padding-bottom: 1rem; border-bottom: 1px solid #3B3320; }
.page-title { font-size: 1.75rem; font-weight: 600; color: #E6C766; letter-spacing: -0.01em; }
.page-sub { color: #B8962E; margin-top: 0.25rem; font-size: 0.98rem; }

/* hero */
.hero { background: #121212; border: 1px solid #3B3320; border-bottom: 3px solid #D4AF37;
        border-radius: 8px; padding: 46px 44px; margin-bottom: 1.8rem; }
.hero-tag { color: #B8962E; font-size: 0.78rem; letter-spacing: 0.14em; font-weight: 600; margin-bottom: 0.8rem; }
.hero-title { color: #E6C766; font-size: 2.15rem; font-weight: 600; line-height: 1.2; letter-spacing: -0.015em; max-width: 680px; }
.hero-text { color: #C9B26B; font-size: 1.02rem; line-height: 1.6; margin-top: 0.9rem; max-width: 640px; }

/* section titles */
.section-title { font-size: 1.1rem; font-weight: 600; color: #E6C766; margin: 2.2rem 0 0.9rem 0;
                 border-left: 3px solid #D4AF37; padding-left: 10px; }

/* cards */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(255px, 1fr)); gap: 14px; }
.card { background: #141414; border: 1px solid #3B3320; border-top: 3px solid #D4AF37; border-radius: 8px; padding: 20px 22px; }
.card-label { color: #B8962E; font-size: 0.72rem; letter-spacing: 0.1em; font-weight: 600; margin-bottom: 0.5rem; }
.card-title { font-weight: 600; color: #E6C766; font-size: 1.02rem; margin-bottom: 0.35rem; }
.card-text { color: #C9B26B; font-size: 0.92rem; line-height: 1.55; }

/* provider cards */
.pcard { background: #141414; border: 1px solid #3B3320; border-top: 3px solid #D4AF37; border-radius: 8px; padding: 16px 18px; }
.pname { font-weight: 600; color: #E6C766; font-size: 1.02rem; }
.pskill { color: #B8962E; font-size: 0.9rem; margin-bottom: 0.7rem; }
.pmeta { color: #C9B26B; font-size: 0.86rem; line-height: 1.7; }
.badge { display: inline-block; padding: 2px 10px; border-radius: 12px; font-size: 0.74rem; font-weight: 600; float: right; }
.badge-ok { background: #D4AF37; color: #0A0A0A; }
.badge-busy { background: #26241E; color: #8F8250; }
.pill { display: inline-block; background: #1B1A17; border: 1px solid #3B3320; color: #D4AF37; padding: 3px 12px;
        border-radius: 12px; font-size: 0.8rem; font-weight: 600; margin-left: 8px; }
.area-head { font-weight: 600; color: #E6C766; margin: 1.4rem 0 0.7rem 0; }

/* metric cards */
[data-testid="stMetric"] { background: #141414; border: 1px solid #3B3320; border-top: 3px solid #D4AF37;
                           border-radius: 8px; padding: 16px 20px; }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] * { color: #B8962E !important; }
[data-testid="stMetricValue"], [data-testid="stMetricValue"] * { color: #D4AF37 !important; font-weight: 600; }

/* buttons */
.stButton > button { background: #D4AF37; color: #0A0A0A; border: 1px solid #D4AF37;
     border-radius: 5px; padding: 0.5rem 1.3rem; font-weight: 600; }
.stButton > button:hover { background: #E6C766; border-color: #E6C766; color: #0A0A0A; }
.stButton > button:focus { box-shadow: 0 0 0 2px #7A6A2C; color: #0A0A0A; }

/* tables, alerts, inputs */
[data-testid="stDataFrame"], [data-testid="stTable"] { border: 1px solid #3B3320; border-radius: 8px; }
[data-testid="stAlert"] { background: #1B1A17; border: 1px solid #3B3320; border-radius: 6px; box-shadow: none; }
[data-testid="stAlert"] * { color: #D4AF37 !important; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * { color: #8F8250 !important; }
label, [data-testid="stWidgetLabel"] * { color: #C9B26B !important; }
[data-baseweb="select"] > div, [data-baseweb="input"] > div, .stNumberInput input, .stTextInput input {
     background: #1B1A17 !important; border-color: #3B3320 !important; color: #D4AF37 !important; }
code, pre { color: #D4AF37 !important; background: #141414 !important; }

/* timeline */
.tl-item { border-left: 2px solid #3B3320; padding: 2px 0 14px 18px; margin-left: 6px; color: #C9B26B; position: relative; }
.tl-item:before { content: ""; position: absolute; left: -6px; top: 6px; width: 10px; height: 10px;
                  border-radius: 50%; background: #5A4E24; }
.tl-now { color: #E6C766; font-weight: 600; }
.tl-now:before { background: #D4AF37; }
</style>
""", unsafe_allow_html=True)

# Streamlit re-runs this file on every click, so we keep our data
# structures in session_state (a memory box that survives clicks).
if "sys" not in st.session_state:
    st.session_state.sys = System()
s = st.session_state.sys

SKILLS = ["Plumber", "Electrician", "Tutor", "AC Repair"]
AREAS = sorted(s.graph.adj)


# =====================================================================
# HELPERS
# =====================================================================
def page_head(title, sub):
    st.markdown(f'<div class="page-head"><div class="page-title">{title}</div>'
                f'<div class="page-sub">{sub}</div></div>', unsafe_allow_html=True)


def section(title):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


def rows(providers):
    return [{
        "ID": p.pid, "Name": p.name, "Skill": p.skill, "Area": p.area,
        "Rating": p.rating, "Experience (yrs)": p.experience,
        "Status": "Available" if p.available else "Busy",
    } for p in providers]


def cards(providers):
    """Provider cards in a responsive grid."""
    out = ['<div class="grid">']
    for p in providers:
        badge = ('<span class="badge badge-ok">Available</span>' if p.available
                 else '<span class="badge badge-busy">Busy</span>')
        out.append(
            f'<div class="pcard">{badge}<div class="pname">{html.escape(p.name)}</div>'
            f'<div class="pskill">{html.escape(p.skill)}</div>'
            f'<div class="pmeta">Rating: <b>{p.rating}</b> / 5<br>'
            f'Experience: {p.experience} years<br>Area {html.escape(p.area)} &nbsp;|&nbsp; ID {p.pid}</div></div>')
    out.append('</div>')
    st.markdown("".join(out), unsafe_allow_html=True)


# =====================================================================
# PAGES
# =====================================================================
def page_home():
    st.markdown(
        '<div class="hero"><div class="hero-tag">LOCAL SERVICES, MATCHED BY LOCATION</div>'
        '<div class="hero-title">Find the nearest trusted professional, faster.</div>'
        '<div class="hero-text">Plumbers, electricians, tutors and AC repair experts, '
        'matched to your area and ranked by rating. Every search, sort and match is '
        'powered by data structures built from scratch.</div></div>',
        unsafe_allow_html=True)

    arr = s.providers.to_array()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total providers", len(arr))
    c2.metric("Available now", sum(p.available for p in arr))
    c3.metric("Areas covered", len(s.graph.adj))
    c4.metric("Service categories", len({p.skill for p in arr}))

    section("What the platform does")
    st.markdown(
        '<div class="grid">'
        '<div class="card"><div class="card-label">NEAREST FIRST</div>'
        '<div class="card-title">Location-based matching</div>'
        '<div class="card-text">Searches the customer\'s own area first, then neighbouring '
        'areas, so the closest professionals always appear first.</div></div>'
        '<div class="card"><div class="card-label">FAIR WORK</div>'
        '<div class="card-title">Rotating job assignment</div>'
        '<div class="card-text">Jobs are shared in turn, so work is spread fairly instead '
        'of always going to the same provider.</div></div>'
        '<div class="card"><div class="card-label">FULL RECORD</div>'
        '<div class="card-title">Job history tracking</div>'
        '<div class="card-text">Every provider keeps a history that can be browsed '
        'forwards and backwards.</div></div>'
        '</div>', unsafe_allow_html=True)

    section("Providers by category")
    counts = {}
    for p in arr:
        counts[p.skill] = counts.get(p.skill, 0) + 1
    st.bar_chart(counts, color="#D4AF37", height=260)

    section("Provider directory")
    st.dataframe(rows(arr), width="stretch", hide_index=True)

    section("Data structures behind the platform")
    st.markdown(
        '<div class="grid">'
        '<div class="card"><div class="card-label">CLO 4</div><div class="card-title">Linked lists</div>'
        '<div class="card-text">Singly (providers), doubly (job history), circular (fair rotation).</div></div>'
        '<div class="card"><div class="card-label">CLO 3</div><div class="card-title">Search and sort</div>'
        '<div class="card-text">Linear and binary search, bubble and insertion sort.</div></div>'
        '<div class="card"><div class="card-label">CLO 5</div><div class="card-title">Tree and graph</div>'
        '<div class="card-text">Binary search tree for IDs, graph with BFS and DFS for areas.</div></div>'
        '</div>', unsafe_allow_html=True)


def page_find():
    page_head("Find a Service",
              "Select the service you need and your area. Results are listed nearest first, best rated first.")
    c1, c2 = st.columns(2)
    skill = c1.selectbox("Service needed", SKILLS)
    area = c2.selectbox("Your area", AREAS)
    if st.button("Find providers"):
        arr = s.providers.to_array()
        found = False
        for a, dist in s.graph.bfs(area):
            m = [p for p in arr if p.area == a and p.skill == skill and p.available]
            m = insertion_sort(m, key=lambda p: p.rating, reverse=True)
            if m:
                found = True
                label = "In your area" if dist == 0 else f"{dist} road(s) away"
                st.markdown(f'<div class="area-head">Area {a}<span class="pill">{label}</span></div>',
                            unsafe_allow_html=True)
                cards(m)
        if not found:
            st.warning("No available provider found for that service.")
    st.caption("Method: breadth-first search over the area map, then insertion sort by rating.")


def page_register():
    page_head("Register or Remove a Provider",
              "New providers are added to the linked list, the search tree and the job rotation.")
    left, right = st.columns(2, gap="large")
    with left:
        section("Register")
        pid = st.number_input("Provider ID", min_value=1, value=200, step=1)
        name = st.text_input("Name")
        skill = st.selectbox("Skill", SKILLS)
        area = st.selectbox("Area", AREAS)
        rating = st.slider("Rating", 0.0, 5.0, 4.0, 0.1)
        exp = st.number_input("Experience (years)", min_value=0, value=1, step=1)
        if st.button("Register provider"):
            if not name.strip():
                st.error("Please enter a name.")
            elif s.bst.search(int(pid))[0]:
                st.error("That ID already exists.")
            else:
                s.register(Provider(int(pid), name.strip(), skill, area, rating, int(exp)))
                st.success(f"{name} has been registered.")
    with right:
        section("Remove")
        del_id = st.number_input("ID to remove", min_value=1, value=101, step=1)
        if st.button("Remove provider"):
            p = s.remove(int(del_id))
            st.success(f"Removed {p.name}.") if p else st.error("ID not found.")
        st.caption("Removing from a linked list only re-points one link, so nothing else shifts.")


def page_search():
    page_head("Search Providers", "Look up providers by name or by ID, and compare how the two methods work.")
    mode = st.radio("Method", ["Linear search (by name)", "Binary search (by ID)"], horizontal=True)
    if mode.startswith("Linear"):
        q = st.text_input("Name (or part of it)")
        if st.button("Search") and q:
            t = time.perf_counter()
            res = linear_search_by_name(s.providers.to_array(), q)
            t = (time.perf_counter() - t) * 1e6
            if res:
                cards(res)
            else:
                st.warning("No match found.")
            st.caption(f"{len(res)} found. Linear search is O(n). Took {t:.1f} microseconds.")
    else:
        pid = st.number_input("Provider ID", min_value=1, value=105, step=1)
        if st.button("Search"):
            arr = insertion_sort(s.providers.to_array(), key=lambda p: p.pid)
            t = time.perf_counter()
            p = binary_search_by_id(arr, int(pid))
            t = (time.perf_counter() - t) * 1e6
            if p:
                cards([p])
            else:
                st.warning("Not found.")
            st.caption(f"IDs are sorted first, because binary search needs sorted data. "
                       f"Binary search is O(log n). Took {t:.1f} microseconds.")


def page_sort():
    page_head("Sort Providers", "Order the directory by rating, experience, name or ID using your choice of algorithm.")
    c1, c2 = st.columns(2)
    field = c1.selectbox("Sort by", ["Rating (high to low)", "Experience (high to low)",
                                     "Name (A-Z)", "ID"])
    method = c2.radio("Method", ["Bubble sort", "Insertion sort"], horizontal=True)
    keys = {
        "Rating (high to low)": (lambda p: p.rating, True),
        "Experience (high to low)": (lambda p: p.experience, True),
        "Name (A-Z)": (lambda p: p.name, False),
        "ID": (lambda p: p.pid, False),
    }
    key, rev = keys[field]
    func = bubble_sort if method == "Bubble sort" else insertion_sort
    t = time.perf_counter()
    res = func(s.providers.to_array(), key, rev)
    t = (time.perf_counter() - t) * 1e6
    st.dataframe(rows(res), hide_index=True, width="stretch")
    st.caption(f"{method} took {t:.1f} microseconds. Both are O(n²) in the worst case.")

    section("Performance comparison")
    if st.button("Run comparison (20 / 200 / 1000 items)"):
        import pandas as pd
        results = []
        for n in (20, 200, 1000):
            data = [Provider(i, "x", "x", "A", round(random.uniform(1, 5), 1), 1) for i in range(n)]
            t = time.perf_counter()
            bubble_sort(data, key=lambda p: p.rating)
            tb = (time.perf_counter() - t) * 1000
            t = time.perf_counter()
            insertion_sort(data, key=lambda p: p.rating)
            ti = (time.perf_counter() - t) * 1000
            results.append({"Items": f"{n} items",
                            "Bubble sort (ms)": round(tb, 2),
                            "Insertion sort (ms)": round(ti, 2)})
        df = pd.DataFrame(results)
        st.bar_chart(df, x="Items", y=["Bubble sort (ms)", "Insertion sort (ms)"],
                     color=["#D4AF37", "#7A6A2C"], stack=False, sort=False, height=300)
        st.dataframe(df, hide_index=True, width="stretch")
        st.caption("Both grow roughly with n squared. Insertion sort is usually faster.")


def page_assign():
    page_head("Fair Job Assignment",
              "The turn moves round a circular list, so work is shared instead of always going to the same provider.")
    skill = st.selectbox("Service needed", SKILLS)
    job = st.text_input("Job description", "Service visit")
    if st.button("Assign next job"):
        circle = s.rotation.get(skill)
        p = circle.next_available() if circle else None
        if p:
            s.history[p.pid].add(job)
            st.success(f"Job assigned to {p.name} (ID {p.pid}). The turn now moves to the next provider.")
        else:
            st.warning("Nobody with that skill is available.")


def page_history():
    page_head("Job History", "Each provider keeps a doubly linked list of jobs that can be browsed in both directions.")
    arr = s.providers.to_array()
    labels = {f"{p.pid} - {p.name} ({p.skill})": p.pid for p in arr}
    choice = st.selectbox("Provider", list(labels))
    h = s.history[labels[choice]]
    c1, c2, _ = st.columns([1, 1, 6])
    if c1.button("Previous"):
        if h.go_prev() is None:
            st.toast("Already at the first entry.")
    if c2.button("Next"):
        if h.go_next() is None:
            st.toast("Already at the latest entry.")
    section("Timeline")
    node, out = h.head, []
    while node:
        cls = "tl-item tl-now" if node is h.current else "tl-item"
        out.append(f'<div class="{cls}">{html.escape(str(node.data))}</div>')
        node = node.next
    st.markdown("".join(out), unsafe_allow_html=True)
    st.caption("The highlighted entry is the current position in the list.")


def page_bst():
    page_head("ID Index", "A binary search tree keeps provider IDs ordered, so lookups skip half the records at each step.")
    pid = st.number_input("Provider ID", min_value=1, value=109, step=1)
    if st.button("Search in tree"):
        p, steps = s.bst.search(int(pid))
        if p:
            cards([p])
        else:
            st.warning("Not found.")
        st.caption(f"Found in {steps} step(s). Average case is O(log n).")
    section("Tree structure")
    dot = ['digraph T { bgcolor="transparent"; node [shape=circle, style=filled, fillcolor="#1B1A17", '
           'color="#D4AF37", fontcolor="#D4AF37", fontname="Helvetica"]; edge [color="#8F8250"];']

    def walk(n):
        if not n:
            return
        for child in (n.left, n.right):
            if child:
                dot.append(f'"{n.provider.pid}" -> "{child.provider.pid}";')
                walk(child)
    walk(s.bst.root)
    if s.bst.root:
        dot.append(f'"{s.bst.root.provider.pid}";')
    dot.append("}")
    st.graphviz_chart("\n".join(dot))
    st.caption("In-order traversal (sorted IDs): " + ", ".join(str(i) for i in s.bst.inorder()))


def page_map():
    page_head("Area Map", "Areas are nodes and roads are edges. Choose two areas to see the route with the fewest roads between them.")
    c1, c2 = st.columns(2)
    start = c1.selectbox("From area", AREAS, index=0)
    goal = c2.selectbox("To area", AREAS, index=len(AREAS) - 1)
    bfs = s.graph.bfs(start)
    dist = dict(bfs)
    path = s.graph.shortest_path(start, goal)
    path_edges = {frozenset((path[i], path[i + 1])) for i in range(len(path) - 1)}

    dot = ['graph G { bgcolor="transparent"; node [shape=circle, style=filled, fontname="Helvetica", color="#D4AF37"]; '
           'edge [color="#8F8250"];']
    for a in s.graph.adj:
        if a == start or a == goal:
            fill, font = "#D4AF37", "#0A0A0A"
        elif a in path:
            fill, font = "#8F7A2A", "#0A0A0A"
        else:
            fill, font = "#1B1A17", "#D4AF37"
        dot.append(f'"{a}" [fillcolor="{fill}", fontcolor="{font}", label="{a}\\n({dist[a]})"];')
    seen = set()
    for a, nbs in s.graph.adj.items():
        for b in nbs:
            if (b, a) not in seen:
                if frozenset((a, b)) in path_edges:
                    dot.append(f'"{a}" -- "{b}" [color="#D4AF37", penwidth=3];')
                else:
                    dot.append(f'"{a}" -- "{b}";')
                seen.add((a, b))
    dot.append("}")

    if start == goal:
        route_text = "You are already in this area (0 roads)."
    else:
        route_text = " → ".join(path) + f"  ({len(path) - 1} roads)"
    st.markdown('<div class="card"><div class="card-label">SHORTEST ROUTE (BREADTH-FIRST SEARCH)</div>'
                f'<div class="card-text">{route_text}</div></div>', unsafe_allow_html=True)
    st.graphviz_chart("\n".join(dot))
    st.caption("The number in brackets is the number of roads from the From area. "
               "Gold circles and thick lines show the shortest route.")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card"><div class="card-label">BREADTH-FIRST ORDER</div>'
                    f'<div class="card-text">{" → ".join(f"{a} ({d})" for a, d in bfs)}</div></div>',
                    unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card"><div class="card-label">DEPTH-FIRST ORDER</div>'
                    f'<div class="card-text">{" → ".join(s.graph.dfs(start))}</div></div>',
                    unsafe_allow_html=True)
    section("Adjacency list")
    st.code("\n".join(f"{a} -> {', '.join(sorted(s.graph.adj[a]))}" for a in sorted(s.graph.adj)),
            language=None)


def page_complexity():
    page_head("Complexity and Design Notes", "Why each structure was chosen, and what each operation costs.")
    section("Why linked lists instead of arrays")
    st.markdown(
        '<div class="card"><div class="card-text">Providers join and leave all the time. In an array, '
        'deleting from the middle shifts every later element. In a linked list, only one link is '
        're-pointed, so the main provider list is a linked list.</div></div>', unsafe_allow_html=True)
    section("Time and space complexity")
    st.table([
        {"Operation": "Add provider (head of list)", "Time": "O(1)", "Space": "O(1)"},
        {"Operation": "Delete provider", "Time": "O(n)", "Space": "O(1)"},
        {"Operation": "Linear search", "Time": "O(n)", "Space": "O(1)"},
        {"Operation": "Binary search (sorted)", "Time": "O(log n)", "Space": "O(1)"},
        {"Operation": "Bubble sort", "Time": "O(n²)", "Space": "O(1)"},
        {"Operation": "Insertion sort", "Time": "O(n²), O(n) if nearly sorted", "Space": "O(1)"},
        {"Operation": "BST insert / search (average)", "Time": "O(log n)", "Space": "O(1)"},
        {"Operation": "BFS / DFS", "Time": "O(V + E)", "Space": "O(V)"},
        {"Operation": "Doubly list add / previous / next", "Time": "O(1)", "Space": "O(1)"},
        {"Operation": "Shortest route between two areas (BFS)", "Time": "O(V + E)", "Space": "O(V)"},
        {"Operation": "Circular list next turn", "Time": "O(n) worst case", "Space": "O(1)"},
    ])
    section("Linked list types")
    st.table([
        {"Type": "Singly", "Direction": "One way", "Used for": "Main provider list"},
        {"Type": "Doubly", "Direction": "Both ways", "Used for": "Job history"},
        {"Type": "Circular", "Direction": "Loops back to the start", "Used for": "Fair job rotation"},
    ])


# =====================================================================
# TOP NAVIGATION
# =====================================================================
nav = st.navigation({
    "Home": [st.Page(page_home, title="Overview", icon=":material/home:", default=True)],
    "Services": [
        st.Page(page_find, title="Find a Service", icon=":material/search:", url_path="find"),
        st.Page(page_assign, title="Fair Job Assignment", icon=":material/sync:", url_path="assign"),
        st.Page(page_history, title="Job History", icon=":material/history:", url_path="history"),
    ],
    "Providers": [
        st.Page(page_register, title="Register / Remove", icon=":material/person_add:", url_path="register"),
        st.Page(page_search, title="Search", icon=":material/manage_search:", url_path="search"),
        st.Page(page_sort, title="Sort", icon=":material/sort:", url_path="sort"),
    ],
    "Insights": [
        st.Page(page_bst, title="ID Index", icon=":material/account_tree:", url_path="index"),
        st.Page(page_map, title="Area Map", icon=":material/map:", url_path="map"),
        st.Page(page_complexity, title="Design Notes", icon=":material/description:", url_path="notes"),
    ],
}, position="top")
nav.run()
