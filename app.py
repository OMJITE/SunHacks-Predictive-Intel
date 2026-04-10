import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from brain import get_ai_report

# Page Config
st.set_page_config(
    page_title="ShieldAI | Predictive Engineering",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# GLOBAL CSS — Dark Neon Forge aesthetic
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Syne:wght@400;700;800&display=swap');

/* ── Root Variables ── */
:root {
    --bg-void:    #050810;
    --bg-panel:   #0b0f1e;
    --bg-card:    #0f1528;
    --border:     #1a2340;
    --neon-cyan:  #00e5ff;
    --neon-green: #00ff9d;
    --neon-red:   #ff3860;
    --neon-amber: #ffb300;
    --text-primary: #e8eeff;
    --text-muted:   #5a6a8a;
    --font-mono:  'Share Tech Mono', monospace;
    --font-head:  'Syne', sans-serif;
}

/* ── Base Reset ── */
html, body, [class*="css"] {
    background-color: var(--bg-void) !important;
    color: var(--text-primary) !important;
    font-family: var(--font-mono) !important;
}

/* ── Animated grid background ── */
.stApp {
    background:
        linear-gradient(rgba(0,229,255,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,229,255,0.03) 1px, transparent 1px),
        var(--bg-void) !important;
    background-size: 40px 40px !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--bg-panel) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { font-family: var(--font-mono) !important; }

/* ── Title ── */
h1 {
    font-family: var(--font-head) !important;
    font-weight: 800 !important;
    font-size: 2.4rem !important;
    background: linear-gradient(90deg, var(--neon-cyan), var(--neon-green));
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    letter-spacing: -0.5px;
    text-transform: uppercase;
    margin-bottom: 0 !important;
}

h2, h3 {
    font-family: var(--font-head) !important;
    font-weight: 700 !important;
    color: var(--text-primary) !important;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    font-size: 0.9rem !important;
}

/* ── Metric Cards ── */
[data-testid="stMetric"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-left: 3px solid var(--neon-cyan) !important;
    border-radius: 4px !important;
    padding: 16px 20px !important;
    position: relative;
    overflow: hidden;
}
[data-testid="stMetric"]::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, var(--neon-cyan), transparent);
}
[data-testid="metric-container"] label {
    font-family: var(--font-mono) !important;
    font-size: 0.7rem !important;
    color: var(--text-muted) !important;
    text-transform: uppercase;
    letter-spacing: 2px;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    font-family: var(--font-head) !important;
    font-size: 2rem !important;
    font-weight: 800 !important;
    color: var(--neon-cyan) !important;
}

/* ── Selectbox ── */
[data-testid="stSelectbox"] > div > div {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    color: var(--text-primary) !important;
    font-family: var(--font-mono) !important;
}
[data-testid="stSelectbox"] label {
    font-size: 0.7rem !important;
    color: var(--text-muted) !important;
    text-transform: uppercase;
    letter-spacing: 2px;
}

/* ── Button ── */
[data-testid="stButton"] > button {
    background: transparent !important;
    border: 1px solid var(--neon-cyan) !important;
    color: var(--neon-cyan) !important;
    font-family: var(--font-mono) !important;
    font-size: 0.85rem !important;
    letter-spacing: 2px;
    text-transform: uppercase;
    padding: 10px 28px !important;
    border-radius: 3px !important;
    transition: all 0.2s ease !important;
    position: relative;
    overflow: hidden;
}
[data-testid="stButton"] > button:hover {
    background: rgba(0, 229, 255, 0.08) !important;
    box-shadow: 0 0 20px rgba(0, 229, 255, 0.25), inset 0 0 20px rgba(0, 229, 255, 0.05) !important;
    transform: translateY(-1px) !important;
}

/* ── Success / Info boxes ── */
[data-testid="stAlert"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-left: 3px solid var(--neon-green) !important;
    border-radius: 4px !important;
    font-family: var(--font-mono) !important;
    font-size: 0.85rem !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
}
[data-testid="stExpander"] summary {
    font-family: var(--font-mono) !important;
    font-size: 0.8rem !important;
    color: var(--text-muted) !important;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* ── Spinner ── */
[data-testid="stSpinner"] p {
    font-family: var(--font-mono) !important;
    color: var(--neon-cyan) !important;
    font-size: 0.8rem !important;
    letter-spacing: 2px;
}

/* ── Table ── */
[data-testid="stTable"] table {
    background: var(--bg-card) !important;
    font-family: var(--font-mono) !important;
    font-size: 0.8rem !important;
    border-collapse: collapse !important;
    width: 100% !important;
}
[data-testid="stTable"] th {
    background: var(--bg-panel) !important;
    color: var(--neon-cyan) !important;
    font-size: 0.7rem !important;
    letter-spacing: 2px;
    text-transform: uppercase;
    border-bottom: 1px solid var(--border) !important;
    padding: 10px 14px !important;
}
[data-testid="stTable"] td {
    color: var(--text-primary) !important;
    border-bottom: 1px solid var(--border) !important;
    padding: 9px 14px !important;
}
[data-testid="stTable"] tr:hover td {
    background: rgba(0, 229, 255, 0.04) !important;
}

/* ── Error ── */
[data-testid="stException"] {
    background: var(--bg-card) !important;
    border-left: 3px solid var(--neon-red) !important;
    font-family: var(--font-mono) !important;
}

/* ── Sidebar status badges ── */
.status-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 2px;
    font-size: 0.72rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    font-family: var(--font-mono);
}
.badge-green {
    background: rgba(0, 255, 157, 0.1);
    border: 1px solid rgba(0, 255, 157, 0.4);
    color: var(--neon-green);
}
.badge-cyan {
    background: rgba(0, 229, 255, 0.1);
    border: 1px solid rgba(0, 229, 255, 0.4);
    color: var(--neon-cyan);
}

/* ── Section divider ── */
.section-rule {
    height: 1px;
    background: linear-gradient(90deg, var(--neon-cyan), transparent);
    margin: 20px 0;
    opacity: 0.4;
}

/* ── Column containers ── */
[data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    background: var(--bg-card) !important;
    padding: 20px !important;
}

/* ── Subheader ── */
[data-testid="stMarkdownContainer"] h3 {
    color: var(--neon-cyan) !important;
    font-size: 0.75rem !important;
    letter-spacing: 3px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 8px;
}

/* ── Plotly chart frames ── */
.js-plotly-plot {
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: var(--bg-void); }
::-webkit-scrollbar-thumb { background: var(--neon-cyan); border-radius: 2px; opacity: 0.5; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding: 8px 0 20px 0;">
        <div style="font-family:'Syne',sans-serif; font-size:1.3rem; font-weight:800;
                    background:linear-gradient(90deg,#00e5ff,#00ff9d);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                    text-transform:uppercase; letter-spacing:1px;">
            ⬡ ShieldAI
        </div>
        <div style="font-size:0.65rem; color:#5a6a8a; letter-spacing:3px; text-transform:uppercase; margin-top:2px;">
            Predictive Engineering v1.0
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-rule"></div>', unsafe_allow_html=True)

    st.markdown("**SYSTEM STATUS**", unsafe_allow_html=False)
    st.markdown("""
    <div style="display:flex; flex-direction:column; gap:8px; margin-top:10px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size:0.75rem; color:#5a6a8a; letter-spacing:1px;">GROQ LPU</span>
            <span class="status-badge badge-green">● ONLINE</span>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size:0.75rem; color:#5a6a8a; letter-spacing:1px;">LANGCHAIN</span>
            <span class="status-badge badge-cyan">◈ OPTIMIZED</span>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size:0.75rem; color:#5a6a8a; letter-spacing:1px;">AI MODEL</span>
            <span class="status-badge badge-green">● READY</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-rule"></div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="font-size:0.65rem; color:#5a6a8a; line-height:1.9; letter-spacing:0.5px;">
        <div>▸ Complexity analysis via Radon</div>
        <div>▸ LLaMA-3.3-70B inference</div>
        <div>▸ Real-time risk matrix</div>
        <div>▸ Predictive failure scoring</div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div style="display:flex; align-items:center; gap:16px; margin-bottom:6px;">
    <div>
        <h1 style="margin:0;">🛡 ShieldAI</h1>
        <div style="font-size:0.72rem; color:#5a6a8a; letter-spacing:3px; text-transform:uppercase; margin-top:4px;">
            Predictive Engineering Intelligence System
        </div>
    </div>
</div>
<div style="height:1px; background:linear-gradient(90deg, #00e5ff44, #00ff9d22, transparent); margin-bottom:28px;"></div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MAIN CONTENT
# ─────────────────────────────────────────────
try:
    df = pd.read_csv("health_metrics.csv")

    col1, col2 = st.columns([1, 2], gap="large")

    # ── LEFT COLUMN ──
    with col1:
        st.markdown("### 📊 Health Overview")

        mcol1, mcol2 = st.columns(2)
        with mcol1:
            st.metric(label="Files Scanned", value=len(df))
        with mcol2:
            high_risk = len(df[df['complexity'] > 10])
            st.metric(label="High Risk", value=high_risk)

        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

        # Risk scatter chart with custom dark theme
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df["complexity"],
            y=df["churn"],
            mode="markers+text",
            text=df["file_name"],
            textposition="top center",
            textfont=dict(size=9, color="#5a6a8a", family="Share Tech Mono"),
            marker=dict(
                size=df["complexity"] * 1.8,
                color=df["complexity"],
                colorscale=[[0, "#00e5ff"], [0.5, "#ffb300"], [1, "#ff3860"]],
                showscale=True,
                colorbar=dict(
                    thickness=8,
                    tickfont=dict(size=9, color="#5a6a8a", family="Share Tech Mono"),
                    outlinecolor="#1a2340",
                    outlinewidth=1,
                ),
                line=dict(color="#0b0f1e", width=1),
                opacity=0.9,
            ),
            hovertemplate="<b>%{text}</b><br>Complexity: %{x}<br>Churn: %{y}<extra></extra>"
        ))

        fig.update_layout(
            title=dict(
                text="RISK MATRIX — COMPLEXITY vs CHURN",
                font=dict(size=10, color="#5a6a8a", family="Share Tech Mono"),
                x=0
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(11,15,30,0.8)",
            font=dict(family="Share Tech Mono", color="#5a6a8a"),
            xaxis=dict(
                title="COMPLEXITY",
                title_font=dict(size=9, color="#5a6a8a"),
                gridcolor="#1a2340",
                tickfont=dict(size=8, color="#5a6a8a"),
                zeroline=False,
            ),
            yaxis=dict(
                title="CHURN",
                title_font=dict(size=9, color="#5a6a8a"),
                gridcolor="#1a2340",
                tickfont=dict(size=8, color="#5a6a8a"),
                zeroline=False,
            ),
            margin=dict(l=10, r=10, t=40, b=10),
            height=340,
        )
        st.plotly_chart(fig, use_container_width=True)

    # ── RIGHT COLUMN ──
    with col2:
        st.markdown("### 🧠 AI Agent Analysis")

        target_file = st.selectbox("Select a file for AI Audit:", df['file_name'].tolist())
        selected_data = df[df['file_name'] == target_file].iloc[0]

        # Mini file stats
        comp_val = selected_data['complexity']
        churn_val = selected_data['churn']
        risk_color = "#ff3860" if comp_val > 15 else "#ffb300" if comp_val > 8 else "#00ff9d"
        risk_label = "CRITICAL" if comp_val > 15 else "ELEVATED" if comp_val > 8 else "NOMINAL"

        st.markdown(f"""
        <div style="display:flex; gap:12px; margin:14px 0 18px 0;">
            <div style="flex:1; background:#0f1528; border:1px solid #1a2340;
                        border-left:3px solid {risk_color}; border-radius:4px; padding:12px 16px;">
                <div style="font-size:0.65rem; color:#5a6a8a; letter-spacing:2px; text-transform:uppercase;">Complexity</div>
                <div style="font-size:1.6rem; font-weight:800; color:{risk_color};
                            font-family:'Syne',sans-serif;">{comp_val}</div>
            </div>
            <div style="flex:1; background:#0f1528; border:1px solid #1a2340;
                        border-left:3px solid #00e5ff; border-radius:4px; padding:12px 16px;">
                <div style="font-size:0.65rem; color:#5a6a8a; letter-spacing:2px; text-transform:uppercase;">Churn Rate</div>
                <div style="font-size:1.6rem; font-weight:800; color:#00e5ff;
                            font-family:'Syne',sans-serif;">{churn_val}</div>
            </div>
            <div style="flex:1; background:#0f1528; border:1px solid #1a2340;
                        border-left:3px solid {risk_color}; border-radius:4px; padding:12px 16px;">
                <div style="font-size:0.65rem; color:#5a6a8a; letter-spacing:2px; text-transform:uppercase;">Risk Level</div>
                <div style="font-size:1.1rem; font-weight:800; color:{risk_color};
                            font-family:'Syne',sans-serif; margin-top:6px;">{risk_label}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🚀 Run Deep AI Audit"):
            with st.spinner("⬡  Consulting Groq LPU via LangChain..."):
                report = get_ai_report(
                    selected_data['file_name'],
                    selected_data['complexity'],
                    selected_data['churn']
                )
                st.markdown("""
                <div style="margin-top:16px; background:#0f1528; border:1px solid #1a2340;
                            border-top:2px solid #00ff9d; border-radius:4px; padding:20px 22px;">
                    <div style="font-size:0.65rem; color:#00ff9d; letter-spacing:3px;
                                text-transform:uppercase; margin-bottom:14px;">
                        ▸ Architect's Report
                    </div>
                """, unsafe_allow_html=True)
                st.success(report)
                st.markdown("</div>", unsafe_allow_html=True)

    # ── RAW DATA TABLE ──
    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    with st.expander("📂 View Raw Engineering Metrics"):
        st.table(df)

except FileNotFoundError:
    st.markdown("""
    <div style="background:#0f1528; border:1px solid #1a2340; border-left:3px solid #ff3860;
                border-radius:4px; padding:24px 28px; margin-top:40px; text-align:center;">
        <div style="font-size:2rem; margin-bottom:8px;">⚠</div>
        <div style="font-size:0.85rem; color:#ff3860; letter-spacing:2px; text-transform:uppercase;">
            health_metrics.csv not found
        </div>
        <div style="font-size:0.75rem; color:#5a6a8a; margin-top:8px; letter-spacing:1px;">
            Run <code style="color:#00e5ff;">python scout.py</code> first to generate metrics.
        </div>
    </div>
    """, unsafe_allow_html=True)