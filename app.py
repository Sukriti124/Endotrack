# ============================================================
#  EndoTrack — Menstrual Fluid Biomarker Risk Stratifier
#  Single-file Streamlit MVP  |  Proof-of-concept only
#  Run:  streamlit run app.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# ──────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EndoTrack",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────────────────────
# CUSTOM CSS  — warm clinical aesthetic, saffron + deep teal
# ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
html, body, p, h1, h2, h3, h4, h5, h6, label, span, div {
    color: #111111 !important;
}

[data-testid="stMarkdownContainer"] {
    color: #111111 !important;
}

.stMetric, .stMetric label, .stMetric div {
    color: #111111 !important;
}

.stTabs [data-baseweb="tab"] {
    color: #111111 !important;
}

button {
    color: #111111 !important;
}
button[kind="secondary"] {
    background-color: white !important;
    color: #111111 !important;
    border: 1px solid #94a3b8 !important;
}

.stNumberInput button {
    background-color: white !important;
    color: #111111 !important;
    border: 1px solid #94a3b8 !important;
}
.stCheckbox p,
.stCheckbox label,
.stCheckbox span,
.stMarkdown p {
    color: #111111 !important;
    font-size: 16px !important;
}
* {
    color: #111111 !important;
}

svg text {
    fill: #111111 !important;
}
em, i {
    font-style: normal !important;
}
.js-plotly-plot text {
    fill: #111111 !important;
}
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: Arial, sans-serif;
color: #111111;
font-size: 16px;
font-weight: 500;

/* ── Background ── */
.stApp {
    background: linear-gradient(135deg, #fdf6ec 0%, #f0f7f7 100%);
}
input, textarea {
    background-color: white !important;
    color: #111111 !important;
    border: 2px solid #94a3b8 !important;
    border-radius: 10px !important;
    padding: 8px !important;
    font-size: 16px !important;
}

.stNumberInput input {
    background-color: white !important;
    color: #111111 !important;
}
/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d4f4f 0%, #0a3a3a 100%);
    color: #f0ede8;
}
[data-testid="stSidebar"] .stMarkdown, 
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stRadio label {
    color: #e8ddd0 !important;
}
section[data-testid="stSidebar"] * {
    color: white !important;
}
[data-testid="stSidebar"] h1, 
[data-testid="stSidebar"] h2, 
[data-testid="stSidebar"] h3 {
    color: #f5c842 !important;
    font-family: 'DM Serif Display', serif;
}

/* ── Hero banner ── */
.hero-banner {
    background: linear-gradient(135deg, #0d4f4f 0%, #1a7a6e 60%, #2a9d8f 100%);
    border-radius: 16px;
    padding: 2.5rem 2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 8px 32px rgba(13,79,79,0.18);
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    font-size: 120px;
    position: absolute;
    right: 2rem;
    top: -10px;
    opacity: 0.13;
}
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.6rem;
    color: #f5c842;
    margin: 0;
    letter-spacing: -0.5px;
}
.hero-subtitle {
    font-size: 1.05rem;
    color: #b2e0d8;
    margin-top: 0.4rem;
    font-weight: 300;
}
.hero-tagline {
    display: inline-block;
    background: rgba(245,200,66,0.18);
    border: 1px solid #f5c842;
    color: #f5c842;
    border-radius: 20px;
    padding: 0.2rem 0.9rem;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-top: 0.8rem;
}

/* ── Section cards ── */
.section-card {
    background: white;
    border-radius: 14px;
    padding: 1.5rem 1.8rem;
    box-shadow: 0 2px 16px rgba(13,79,79,0.07);
    border-left: 4px solid #2a9d8f;
    margin-bottom: 1.2rem;
}
.section-card h3 {
    font-family: 'DM Serif Display', serif;
    color: #0d4f4f;
    margin-top: 0;
}

/* ── Risk badge ── */
.risk-badge-low    { background:#d4edda; color:#155724; border:2px solid #28a745; }
.risk-badge-mod    { background:#fff3cd; color:#856404; border:2px solid #ffc107; }
.risk-badge-high   { background:#f8d7da; color:#721c24; border:2px solid #dc3545; }
.risk-badge {
    display:inline-block; border-radius:30px;
    padding:0.4rem 1.4rem; font-size:1.1rem;
    font-weight:700; letter-spacing:0.5px;
}

/* ── Metric cards ── */
.metric-row { display:flex; gap:1rem; flex-wrap:wrap; margin-bottom:1rem; }
.metric-card {
    flex:1; min-width:130px;
    background:white; border-radius:12px;
    padding:1rem 1.2rem;
    box-shadow:0 2px 10px rgba(0,0,0,0.07);
    text-align:center;
}
.metric-card .val { font-size:1.8rem; font-weight:700; color:#0d4f4f; }
.metric-card .lbl { font-size:0.75rem; color:#6c757d; text-transform:uppercase; letter-spacing:0.5px; }

/* ── Disclaimer ── */
.disclaimer {
    background:#fff3cd; border-left:4px solid #ffc107;
    border-radius:8px; padding:0.8rem 1.2rem;
    font-size:0.83rem; color:#6b4700; margin-bottom:1rem;
}

/* ── Pathway box ── */
.pathway-box {
    background: linear-gradient(135deg, #e8f4f8 0%, #f0f7f5 100%);
    border-radius:12px; padding:1.2rem 1.5rem;
    border:1px solid #b2d8d8; margin-top:0.8rem;
}
.pathway-box h4 { color:#0d4f4f; margin-top:0; font-family:'DM Serif Display',serif; }

/* ── Step numbers ── */
.step-num {
    display:inline-block; width:28px; height:28px;
    background:#2a9d8f; color:white; border-radius:50%;
    text-align:center; line-height:28px;
    font-weight:700; font-size:0.85rem; margin-right:8px;
}
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
# REFERENCE DATABASE  (literature-curated placeholder values)
# ──────────────────────────────────────────────────────────────
REFERENCE_DB = pd.DataFrame({
    "Biomarker": ["miR-21", "miR-451", "miR-141", "miR-200b", "HMGB1", "IL-6", "TNF-alpha", "CA-125"],
    "Unit": ["fold-change", "fold-change", "fold-change", "fold-change", "ng/mL", "pg/mL", "pg/mL", "U/mL"],
    "Healthy_mean": [1.0, 1.0, 1.0, 1.0, 5.0, 4.0, 8.0, 12.0],
    "Healthy_sd": [0.3, 0.25, 0.2, 0.2, 1.5, 1.5, 2.5, 5.0],
    "Endo_mean": [3.8, 0.35, 0.28, 0.30, 18.0, 22.0, 35.0, 65.0],
    "Endo_sd": [0.8, 0.10, 0.08, 0.09, 5.0, 7.0, 10.0, 20.0],
    # Weight for scoring (sum=1.0)
    "Weight": [0.18, 0.12, 0.10, 0.10, 0.14, 0.14, 0.12, 0.10],
    # Direction: 'up' means elevated = risk, 'down' means decreased = risk
    "Direction": ["up", "down", "down", "down", "up", "up", "up", "up"],
    "Pathway": [
        "NF-κB / inflammation (miR-21 promotes survival, suppresses PTEN)",
        "Cellular stress / oxidative damage marker",
        "EMT suppressor — decreased = epithelial-mesenchymal transition risk",
        "EMT suppressor — decreased = epithelial-mesenchymal transition risk",
        "DAMP / NF-κB activation; released during cellular damage",
        "NF-κB cytokine; drives peritoneal inflammation in endometriosis",
        "NF-κB cytokine; promotes endometrial cell survival & adhesion",
        "Glycoprotein elevated in endometrial lesions; not specific alone",
    ]
})

QUESTIONNAIRE_WEIGHTS = {
    "family_history": 0.20,
    "severe_pain": 0.18,
    "pain_work": 0.15,
    "infertility": 0.15,
    "short_cycle": 0.10,
    "heavy_bleeding": 0.10,
    "pesticide": 0.06,
    "plastic_bpa": 0.04,
    "biomass_smoke": 0.02,
}

# Demo values
DEMO_LOW = {
    "miR-21": 0.9, "miR-451": 1.05, "miR-141": 0.95, "miR-200b": 1.0,
    "HMGB1": 5.2, "IL-6": 4.5, "TNF-alpha": 8.5, "CA-125": 14.0
}
DEMO_HIGH = {
    "miR-21": 4.2, "miR-451": 0.28, "miR-141": 0.22, "miR-200b": 0.25,
    "HMGB1": 22.0, "IL-6": 26.0, "TNF-alpha": 38.0, "CA-125": 78.0
}


# ──────────────────────────────────────────────────────────────
# SCORING ENGINE
# ──────────────────────────────────────────────────────────────
def score_biomarker(biomarker_row, patient_val):
    """Return 0-1 score for a single biomarker."""
    h_mean = biomarker_row["Healthy_mean"]
    e_mean = biomarker_row["Endo_mean"]
    direction = biomarker_row["Direction"]
    if direction == "up":
        # Normalize: 0 = healthy mean, 1 = endo mean
        score = (patient_val - h_mean) / (e_mean - h_mean + 1e-9)
    else:
        # Decreased markers: 0 = healthy mean, 1 = endo mean (lower)
        score = (h_mean - patient_val) / (h_mean - e_mean + 1e-9)
    return float(np.clip(score, 0, 1))


def compute_risk(patient_values: dict, questionnaire: dict):
    """
    Returns: total_score (0-100), biomarker_scores dict,
             questionnaire_score, risk_category, per_biomarker_contributions
    """
    bm_raw_scores = {}
    bm_contributions = {}
    bm_score_total = 0.0
    bm_weight_total = 0.0

    for _, row in REFERENCE_DB.iterrows():
        bm = row["Biomarker"]
        if bm in patient_values and patient_values[bm] is not None:
            s = score_biomarker(row, patient_values[bm])
            w = row["Weight"]
            bm_raw_scores[bm] = s
            bm_contributions[bm] = s * w
            bm_score_total += s * w
            bm_weight_total += w

    bm_normalized = (bm_score_total / bm_weight_total) if bm_weight_total > 0 else 0

    q_score_raw = 0.0
    q_weight_total = sum(QUESTIONNAIRE_WEIGHTS.values())
    for k, w in QUESTIONNAIRE_WEIGHTS.items():
        if questionnaire.get(k, False):
            q_score_raw += w
    q_normalized = q_score_raw / q_weight_total

    # Weighted blend: 65% biomarkers, 35% questionnaire
    combined = 0.65 * bm_normalized + 0.35 * q_normalized
    total_score = round(combined * 100, 1)

    if total_score < 35:
        category = "Low"
    elif total_score < 65:
        category = "Moderate"
    else:
        category = "High"

    return total_score, bm_raw_scores, bm_contributions, q_normalized * 100, category


# ──────────────────────────────────────────────────────────────
# SIDEBAR NAVIGATION
# ──────────────────────────────────────────────────────────────
pages = [
    "🏠 Home",
    "🧬 Biomarker Input",
    "📋 Questionnaire",
    "📊 Risk Report"
]

with st.sidebar:
        st.markdown("## EndoTrack")
        st.markdown("---")


        page = st.radio(
            "Navigate",
            pages,
            key="page",
            label_visibility="collapsed"
        )


        st.markdown("---")
        st.markdown("**ℹ️ About**")
        st.markdown(
        "EndoTrack is a **proof-of-concept** risk stratification tool. "
        "It does **not** diagnose endometriosis. All outputs are for "
        "research/clinical decision-support purposes only.",
        unsafe_allow_html=False
    )
        st.markdown("---")
        st.markdown("**📚 Reference DB**")
        st.markdown("Literature-curated placeholder values (RT-qPCR fold-change basis)")
        if st.button("📖 View Reference DB"):
            st.dataframe(REFERENCE_DB[["Biomarker", "Unit", "Healthy_mean", "Endo_mean"]], use_container_width=True)

# ──────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ──────────────────────────────────────────────────────────────
if "biomarker_values" not in st.session_state:
    st.session_state.biomarker_values = {bm: None for bm in REFERENCE_DB["Biomarker"]}
if "questionnaire" not in st.session_state:
    st.session_state.questionnaire = {k: False for k in QUESTIONNAIRE_WEIGHTS}
if "patient_name" not in st.session_state:
    st.session_state.patient_name = "Patient"

# ══════════════════════════════════════════════════════════════
#  PAGE 1 — HOME
# ══════════════════════════════════════════════════════════════




if page == "🏠 Home":
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-title">EndoTrack</div>
        <div class="hero-subtitle">AI-Assisted Menstrual Fluid Biomarker Risk Stratification Platform</div>
        <div class="hero-tagline">🧬 Biohackathon MVP · Proof of Concept · Not a Diagnostic Tool</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer">
    ⚠️ <strong>Disclaimer:</strong> EndoTrack is a <em>proof-of-concept</em> risk stratification tool 
    built for a 48-hour biohackathon. It does <strong>not diagnose</strong> endometriosis. 
    All biomarker thresholds are literature-curated placeholders. Always consult a qualified gynecologist.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("""
        <div class="section-card">
        <h3> What is EndoTrack?</h3>
        <p>Endometriosis affects an estimated <strong>1 in 10 women</strong> worldwide, yet the average 
        diagnostic delay is <strong>7–10 years</strong>. In Nepal and South Asia, lack of awareness, 
        limited specialist access, and social stigma make this delay even longer.</p>
        <p>EndoTrack proposes a minimally invasive, culturally accessible approach: 
        analysis of <strong>menstrual fluid (period blood)</strong> collected non-invasively. 
        The lab performs <strong>RT-qPCR</strong> for microRNA biomarkers and measures inflammatory 
        proteins. These values are entered here for <em>risk stratification and referral prioritization</em>.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="section-card">
        <h3>🔬 The Science: RT-qPCR & Delta-Delta Ct</h3>
        <p>MicroRNA expression is measured using <strong>Reverse Transcription quantitative PCR (RT-qPCR)</strong>. 
        Values are normalized using the <strong>ΔΔCt method</strong> and reported as 
        <em>fold-change relative to a healthy reference gene</em> (e.g., RNU6B or miR-16).</p>
        <ul>
        <li><strong>Fold-change = 1.0</strong> → same as healthy control</li>
        <li><strong>Fold-change > 1.0</strong> → upregulated (e.g., miR-21 ↑ in endometriosis)</li>
        <li><strong>Fold-change < 1.0</strong> → downregulated (e.g., miR-141 ↓ in endometriosis)</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="section-card">
        <h3>🧭 NF-κB Inflammation Pathway</h3>
        <div class="pathway-box">
        <h4>Central Disease Mechanism</h4>
        <p>The NF-κB (Nuclear Factor kappa B) pathway is a master regulator of inflammation. 
        In endometriosis, retrograde menstruation triggers NF-κB activation, leading to:</p>
        <p><strong>DAMP release (HMGB1) → NF-κB activation → IL-6 + TNF-α surge 
        → miR-21 upregulation → PTEN suppression → lesion survival & proliferation</strong></p>
        <p>Meanwhile, EMT-suppressor miRNAs (miR-141, miR-200b, miR-451) are 
        <em>silenced</em>, enabling ectopic endometrial cell invasion.</p>
        </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card">
        <h3>📋 How It Works</h3>
        <p><span class="step-num">1</span> Patient provides menstrual fluid sample at clinic</p>
        <p><span class="step-num">2</span> Lab runs RT-qPCR + ELISA for 8 biomarkers</p>
        <p><span class="step-num">3</span> Clinician enters values + symptom questionnaire here</p>
        <p><span class="step-num">4</span> App compares to reference database</p>
        <p><span class="step-num">5</span> Weighted score generates risk category</p>
        <p><span class="step-num">6</span> Visual report supports referral decision</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="section-card">
        <h3>🧬 Biomarkers Analyzed</h3>
        """, unsafe_allow_html=True)

        for _, row in REFERENCE_DB.iterrows():
            dir_icon = "⬆️" if row["Direction"] == "up" else "⬇️"
            st.markdown(f"**{row['Biomarker']}** {dir_icon} — {row['Unit']}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("""
        <div class="section-card">
        <h3>🎯 Risk Categories</h3>
        <p><span class="risk-badge risk-badge-low">LOW</span> Score 0–34 · Routine follow-up</p>
        <p><span class="risk-badge risk-badge-mod">MODERATE</span> Score 35–64 · Enhanced monitoring</p>
        <p><span class="risk-badge risk-badge-high">HIGH</span> Score 65–100 · Urgent specialist referral</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Try a demo patient:**")
    col_d1, col_d2, col_d3 = st.columns(3)
    with col_d1:
        if st.button("🟢 Load Low-Risk Demo"):
            for bm, val in DEMO_LOW.items():
                st.session_state.biomarker_values[bm] = val
            st.session_state.patient_name = "Demo Patient — Low Risk"
            st.success("Low-risk demo loaded! Go to Biomarker Input to review.")
    with col_d2:
        if st.button("🔴 Load High-Risk Demo"):
            for bm, val in DEMO_HIGH.items():
                st.session_state.biomarker_values[bm] = val
            st.session_state.patient_name = "Demo Patient — High Risk"
            st.success("High-risk demo loaded! Go to Biomarker Input to review.")
    with col_d3:
        if st.button("🔄 Reset All Data"):
            st.session_state.biomarker_values = {bm: None for bm in REFERENCE_DB["Biomarker"]}
            st.session_state.questionnaire = {k: False for k in QUESTIONNAIRE_WEIGHTS}
            st.session_state.patient_name = "Patient"
            st.info("All data reset.")

# ══════════════════════════════════════════════════════════════
#  PAGE 2 — BIOMARKER INPUT
# ══════════════════════════════════════════════════════════════
elif page == "🧬 Biomarker Input":
    st.markdown("""
    <div class="hero-banner" style="padding:1.5rem 2rem;">
        <div class="hero-title" style="font-size:1.8rem;">🧬 Biomarker Input</div>
        <div class="hero-subtitle">Enter RT-qPCR fold-change and ELISA values from the lab report</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer">
    💡 <strong>Note:</strong> Fold-change values are calculated using the <strong>ΔΔCt method</strong>. 
    A value of <strong>1.0 = healthy control reference</strong>. 
    HMGB1, IL-6, TNF-α and CA-125 are entered in their respective ELISA units.
    </div>
    """, unsafe_allow_html=True)

    patient_name = st.text_input("Patient ID / Name (optional)", value=st.session_state.patient_name)
    st.session_state.patient_name = patient_name

    st.markdown("---")

    col_l, col_r = st.columns(2)

    mirna_markers = ["miR-21", "miR-451", "miR-141", "miR-200b"]
    protein_markers = ["HMGB1", "IL-6", "TNF-alpha", "CA-125"]

    with col_l:
        st.markdown("""<div class="section-card"><h3>🧬 MicroRNA Biomarkers (fold-change)</h3>""",
                    unsafe_allow_html=True)

        for bm in mirna_markers:
            row = REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm].iloc[0]
            dir_txt = "⬆️ elevated in endo" if row["Direction"] == "up" else "⬇️ decreased in endo"
            current = st.session_state.biomarker_values.get(bm)
            val = st.number_input(
                f"{bm} ({dir_txt})",
                min_value=0.0, max_value=20.0, step=0.01,
                value=float(current) if current is not None else float(row["Healthy_mean"]),
                key=f"bm_{bm}",
                help=f"Healthy ≈ {row['Healthy_mean']} | Endometriosis ≈ {row['Endo_mean']} fold-change"
            )
            st.session_state.biomarker_values[bm] = val

            # Mini reference bar
            h, e = row["Healthy_mean"], row["Endo_mean"]
            pct = int(np.clip((val - min(h, e)) / (abs(e - h) + 0.01) * 100, 0, 100))
            color = "#dc3545" if (row["Direction"] == "up" and val > h * 1.5) or \
                                 (row["Direction"] == "down" and val < h * 0.6) else "#28a745"
            st.progress(pct, text=f"Healthy: {h} | Endo ref: {e}")

        st.markdown("</div>", unsafe_allow_html=True)

    with col_r:
        st.markdown("""<div class="section-card"><h3>🔬 Protein / Inflammatory Markers</h3>""",
                    unsafe_allow_html=True)

        for bm in protein_markers:
            row = REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm].iloc[0]
            dir_txt = "⬆️ elevated in endo"
            current = st.session_state.biomarker_values.get(bm)
            max_val = {"HMGB1": 100.0, "IL-6": 200.0, "TNF-alpha": 300.0, "CA-125": 500.0}[bm]
            val = st.number_input(
                f"{bm} ({row['Unit']}) — {dir_txt}",
                min_value=0.0, max_value=max_val, step=0.1,
                value=float(current) if current is not None else float(row["Healthy_mean"]),
                key=f"bm_{bm}",
                help=f"Healthy ≈ {row['Healthy_mean']} | Endometriosis ≈ {row['Endo_mean']} {row['Unit']}"
            )
            st.session_state.biomarker_values[bm] = val
            pct = int(
                np.clip((val - row["Healthy_mean"]) / (row["Endo_mean"] - row["Healthy_mean"] + 0.01) * 100, 0, 100))
            st.progress(pct, text=f"Healthy: {row['Healthy_mean']} | Endo ref: {row['Endo_mean']} {row['Unit']}")

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")

    # Quick preview chart
    bm_vals = st.session_state.biomarker_values
    if any(v is not None for v in bm_vals.values()):
        st.markdown("### 📊 Quick Biomarker Overview")
        df_plot = REFERENCE_DB.copy()
        df_plot["Patient"] = [bm_vals.get(bm, np.nan) for bm in df_plot["Biomarker"]]
        df_plot["Patient_norm"] = df_plot.apply(
            lambda r: np.clip((r["Patient"] - r["Healthy_mean"]) / (r["Endo_mean"] - r["Healthy_mean"] + 0.01), -0.5,
                              1.5),
            axis=1
        )

        fig = go.Figure()
        colors = ["#dc3545" if v > 0.5 else "#2a9d8f" for v in df_plot["Patient_norm"]]
        fig.add_trace(go.Bar(
            x=df_plot["Biomarker"],
            y=df_plot["Patient_norm"],
            marker_color=colors,
            name="Patient (normalized to endo range)"
        ))
        fig.add_hline(y=0, line_dash="dot", line_color="#6c757d", annotation_text="Healthy baseline")
        fig.add_hline(y=1, line_dash="dot", line_color="#dc3545", annotation_text="Endo reference")
        fig.update_layout(
            title="Normalized Biomarker Position (0 = healthy, 1 = endo reference)",
            yaxis_title="Normalized Score",
            yaxis=dict(
                tickfont=dict(color="black"),
                title_font=dict(color="black")
            ),


            plot_bgcolor="white", paper_bgcolor="white",
            height=350,
            font=dict(
                family="Arial, sans-serif",
                color="black",
                size=14
            )
        )
        st.plotly_chart(fig, use_container_width=True)

    st.success("✅ Values saved. Proceed to Questionnaire →")
    if st.button("Proceed to Questionnaire →"):
        st.rerun()

# ══════════════════════════════════════════════════════════════
#  PAGE 3 — QUESTIONNAIRE
# ══════════════════════════════════════════════════════════════
elif page == "📋 Questionnaire":
    st.markdown("""
    <div class="hero-banner" style="padding:1.5rem 2rem;">
        <div class="hero-title" style="font-size:1.8rem;">📋 Symptom & Exposure Questionnaire</div>
        <div class="hero-subtitle">Clinical history, symptoms, and South Asian environmental risk factors</div>
    </div>
    """, unsafe_allow_html=True)

    q = st.session_state.questionnaire

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""<div class="section-card"><h3>👨‍👩‍👧 Clinical History</h3>""", unsafe_allow_html=True)
        q["family_history"] = st.checkbox(
            "Family history of endometriosis (mother/sister)", value=q["family_history"],
            help="Weight: 20% — Strongest genetic risk factor"
        )
        q["infertility"] = st.checkbox(
            "History of infertility or difficulty conceiving", value=q["infertility"],
            help="Weight: 15% — Endometriosis is a leading cause of infertility"
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("""<div class="section-card"><h3>🩸 Menstrual Symptoms</h3>""", unsafe_allow_html=True)
        q["severe_pain"] = st.checkbox(
            "Severe menstrual pain (dysmenorrhea)", value=q["severe_pain"],
            help="Weight: 18% — Most common symptom"
        )
        q["pain_work"] = st.checkbox(
            "Pain affecting school/work/daily life", value=q["pain_work"],
            help="Weight: 15% — Marker of severity"
        )
        q["short_cycle"] = st.checkbox(
            "Short menstrual cycle (< 27 days)", value=q["short_cycle"],
            help="Weight: 10% — Associated with increased retrograde flow"
        )
        q["heavy_bleeding"] = st.checkbox(
            "Heavy menstrual bleeding (menorrhagia)", value=q["heavy_bleeding"],
            help="Weight: 10% — Increases retrograde volume"
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col3:
        st.markdown("""<div class="section-card"><h3>🌿 Environmental Exposures (South Asia)</h3>""",
                    unsafe_allow_html=True)
        q["pesticide"] = st.checkbox(
            "Regular pesticide/agrochemical exposure", value=q["pesticide"],
            help="Weight: 6% — Dioxins & endocrine disruptors; relevant in agricultural Nepal"
        )
        q["plastic_bpa"] = st.checkbox(
            "High plastic/BPA exposure (food storage, water)", value=q["plastic_bpa"],
            help="Weight: 4% — BPA acts as xenoestrogen"
        )
        q["biomass_smoke"] = st.checkbox(
            "Biomass cooking smoke exposure (wood/dung fuel)", value=q["biomass_smoke"],
            help="Weight: 2% — Common in rural Nepal; contains PAHs"
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.session_state.questionnaire = q

    # Score preview
    total_q = sum(QUESTIONNAIRE_WEIGHTS[k] * (1 if v else 0) for k, v in q.items())
    total_w = sum(QUESTIONNAIRE_WEIGHTS.values())
    q_pct = round(total_q / total_w * 100, 1)

    active_factors = [k.replace("_", " ").title() for k, v in q.items() if v]

    st.markdown("---")
    st.markdown(f"**Questionnaire risk contribution: {q_pct}%** of maximum questionnaire score")
    st.progress(int(q_pct))

    if active_factors:
        st.markdown("**Active risk factors:** " + " · ".join([f"`{f}`" for f in active_factors]))
    else:
        st.info("No risk factors selected yet.")

    st.success("✅ Questionnaire saved. Proceed to Risk Report →")
    if st.button("Generate Risk Report ➜"):

        st.rerun()

# ══════════════════════════════════════════════════════════════
#  PAGE 4 — RISK REPORT
# ══════════════════════════════════════════════════════════════
elif page == "📊 Risk Report":
    st.markdown("""
    <div class="hero-banner" style="padding:1.5rem 2rem;">
        <div class="hero-title" style="font-size:1.8rem;">📊 Risk Stratification Report</div>
        <div class="hero-subtitle">Transparent weighted scoring · Not a diagnosis</div>
    </div>
    """, unsafe_allow_html=True)

    bm_vals = st.session_state.biomarker_values
    q_vals = st.session_state.questionnaire
    name = st.session_state.patient_name

    # Check if values entered
    entered = {k: v for k, v in bm_vals.items() if v is not None}
    if len(entered) < 4:
        st.warning("⚠️ Please enter at least 4 biomarker values in the Biomarker Input section first.")
        st.stop()

    # ── Compute scores ──
    total_score, bm_raw, bm_contrib, q_score, category = compute_risk(bm_vals, q_vals)

    # ── Risk badge ──
    badge_class = {"Low": "risk-badge-low", "Moderate": "risk-badge-mod", "High": "risk-badge-high"}[category]
    rec = {
        "Low": "Routine follow-up recommended. Reassess in 12 months or if symptoms worsen.",
        "Moderate": "Enhanced monitoring recommended. Consider specialist consultation within 3–6 months.",
        "High": "Urgent gynecologist referral recommended for laparoscopic evaluation."
    }[category]

    st.markdown(f"""
    <div class="section-card" style="text-align:center; padding:2rem;">
        <p style="font-size:0.85rem;color:#6c757d;text-transform:uppercase;letter-spacing:1px;">
            Patient: {name}
        </p>
        <div style="font-size:4rem;font-family:'DM Serif Display',serif;color:#0d4f4f;">{total_score}</div>
        <div style="color:#6c757d;margin-bottom:0.8rem;">Risk Score (0–100)</div>
        <span class="risk-badge {badge_class}">{category.upper()} RISK</span>
        <p style="margin-top:1rem;color:#495057;">{rec}</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Score breakdown ──
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        bm_score_display = round((sum(bm_contrib.values()) / sum(REFERENCE_DB["Weight"])) * 100, 1)
        st.metric("🧬 Biomarker Score (65% weight)", f"{bm_score_display}/100")
    with col_s2:
        st.metric("📋 Questionnaire Score (35% weight)", f"{round(q_score, 1)}/100")

    st.markdown("---")

    # ════════════════════
    #  CHARTS
    # ════════════════════
    st.markdown("## 📈 Visual Analysis")

    tab1, tab2, tab3 = st.tabs(["🕷️ Radar Chart", "🌡️ Heatmap", "📊 Contribution Chart"])

    # ── Tab 1: Radar ──
    with tab1:
        st.markdown("**Patient profile vs. healthy control vs. endometriosis reference**")

        categories = list(REFERENCE_DB["Biomarker"])


        # Normalize all to 0-1 scale for radar
        def normalize_for_radar(bm, val):
            row = REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm].iloc[0]
            h, e = row["Healthy_mean"], row["Endo_mean"]
            r = abs(e - h) + 0.01
            return np.clip((val - min(h, e)) / (max(h, e) - min(h, e) + 0.01), 0, 1.5)


        patient_radar = [normalize_for_radar(bm, bm_vals.get(bm, REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm][
            "Healthy_mean"].values[0]))
                         for bm in categories]
        healthy_radar = [0.0] * len(categories)
        endo_radar = [1.0] * len(categories)

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=healthy_radar + [healthy_radar[0]],
            theta=categories + [categories[0]],
            fill='toself', fillcolor='rgba(40,167,69,0.12)',
            line=dict(color='#28a745', width=2),
            name='Healthy Control'
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=endo_radar + [endo_radar[0]],
            theta=categories + [categories[0]],
            fill='toself', fillcolor='rgba(220,53,69,0.08)',
            line=dict(color='#dc3545', width=2, dash='dot'),
            name='Endo Reference'
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=patient_radar + [patient_radar[0]],
            theta=categories + [categories[0]],
            fill='toself', fillcolor='rgba(13,79,79,0.18)',
            line=dict(color='#0d4f4f', width=3),
            name=f'Patient ({name})',
            marker=dict(size=8)
        ))
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1.5])),
            showlegend=True, height=480,
            font=dict(family="DM Sans, sans-serif"),
            paper_bgcolor="white"
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    # ── Tab 2: Heatmap ──
    with tab2:
        st.markdown("**Biomarker expression heatmap — patient vs. profiles**")

        profiles = {"Healthy": [], "Patient": [], "Endo Ref": []}
        for bm in REFERENCE_DB["Biomarker"]:
            row = REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm].iloc[0]
            h, e = row["Healthy_mean"], row["Endo_mean"]
            p = bm_vals.get(bm) or h
            # Normalize 0-1
            lo, hi = min(h, e), max(h, e)
            rng = hi - lo + 0.01
            profiles["Healthy"].append(np.clip((h - lo) / rng, 0, 1))
            profiles["Patient"].append(np.clip((p - lo) / rng, 0, 1))
            profiles["Endo Ref"].append(1.0)

        hm_data = np.array([profiles["Healthy"], profiles["Patient"], profiles["Endo Ref"]])

        fig_hm = go.Figure(go.Heatmap(
            z=hm_data,
            x=list(REFERENCE_DB["Biomarker"]),
            y=["Healthy Control", f"Patient ({name})", "Endo Reference"],
            colorscale=[
                [0.0, "#22c55e"],
                [0.5, "#facc15"],
                [1.0, "#ef4444"]
            ],
            showscale=True,
            colorbar=dict(title="Risk Level"),
            text=[[f"{v:.2f}" for v in row] for row in hm_data],
            texttemplate="%{text}",
        ))
        fig_hm.update_layout(
            height=280, paper_bgcolor="white",
            font=dict(family="DM Sans, sans-serif"),
            title="Normalized Expression Heatmap (0=low risk, 1=high risk)"
        )
        st.plotly_chart(fig_hm, use_container_width=True)

    # ── Tab 3: Contribution Bar ──
    with tab3:
        st.markdown("**Which biomarkers contributed most to the risk score?**")

        contrib_df = pd.DataFrame({
            "Biomarker": list(bm_contrib.keys()),
            "Contribution": [round(v * 100, 2) for v in bm_contrib.values()],
            "Raw Score": [round(bm_raw.get(bm, 0) * 100, 1) for bm in bm_contrib.keys()]
        }).sort_values("Contribution", ascending=True)

        colors = ["#dc3545" if v > 8 else "#f5c842" if v > 4 else "#2a9d8f"
                  for v in contrib_df["Contribution"]]

        fig_bar = go.Figure(go.Bar(
            x=contrib_df["Contribution"],
            y=contrib_df["Biomarker"],
            orientation='h',
            marker_color=colors,
            text=[f"{v:.1f}%" for v in contrib_df["Contribution"]],
            textposition='outside'
        ))
        fig_bar.update_layout(
            xaxis_title="Contribution to Risk Score (%)",
            height=360, paper_bgcolor="white", plot_bgcolor="white",
            font=dict(
                family="Arial, sans-serif",
                color="black",
                size=14
            ),

            xaxis=dict(
                tickfont=dict(color="black"),
                title_font=dict(color="black")
            ),

            yaxis=dict(
                tickfont=dict(color="black"),
                title_font=dict(color="black")
            ),
            title="Biomarker Contribution to Total Risk Score"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")

    # ════════════════════
    #  DETAILED REPORT
    # ════════════════════
    st.markdown("## 📝 Detailed Clinical Report")

    # Biomarker findings
    st.markdown("""<div class="section-card"><h3>🧬 Biomarker Findings</h3>""", unsafe_allow_html=True)
    elevated_bms, decreased_bms, normal_bms = [], [], []
    for bm, raw_s in bm_raw.items():
        row = REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm].iloc[0]
        if raw_s > 0.5:
            if row["Direction"] == "up":
                elevated_bms.append((bm, raw_s, row["Pathway"]))
            else:
                decreased_bms.append((bm, raw_s, row["Pathway"]))
        else:
            normal_bms.append(bm)

    if elevated_bms:
        st.markdown("**🔴 Elevated markers (↑ risk):**")
        for bm, s, path in elevated_bms:
            val = bm_vals.get(bm, "N/A")
            row = REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm].iloc[0]
            st.markdown(
                f"- **{bm}** = {val} {row['Unit']} (score: {round(s * 100, 0):.0f}%) — _{path}_"
            )

    if decreased_bms:
        st.markdown("**🔵 Decreased markers (↓ protective effect → ↑ risk):**")
        for bm, s, path in decreased_bms:
            val = bm_vals.get(bm, "N/A")
            row = REFERENCE_DB[REFERENCE_DB["Biomarker"] == bm].iloc[0]
            st.markdown(
                f"- **{bm}** = {val} {row['Unit']} (score: {round(s * 100, 0):.0f}%) — _{path}_"
            )

    if normal_bms:
        st.markdown(f"**🟢 Within normal range:** {', '.join(normal_bms)}")
    st.markdown("</div>", unsafe_allow_html=True)

    # Questionnaire findings
    active_q = {k: v for k, v in q_vals.items() if v}
    if active_q:
        st.markdown("""<div class="section-card"><h3>📋 Questionnaire Risk Factors</h3>""",
                    unsafe_allow_html=True)
        q_labels = {
            "family_history": "Family history of endometriosis",
            "severe_pain": "Severe dysmenorrhea",
            "pain_work": "Pain affecting daily functioning",
            "infertility": "Infertility history",
            "short_cycle": "Short menstrual cycle (< 27 days)",
            "heavy_bleeding": "Heavy menstrual bleeding",
            "pesticide": "Pesticide/agrochemical exposure",
            "plastic_bpa": "BPA/plastic exposure",
            "biomass_smoke": "Biomass cooking smoke exposure",
        }
        for k in active_q:
            w = QUESTIONNAIRE_WEIGHTS[k]
            st.markdown(f"- ✅ **{q_labels[k]}** (weight: {int(w * 100)}%)")
        st.markdown("</div>", unsafe_allow_html=True)

    # Pathway explanation
    st.markdown("""
    <div class="section-card">
    <h3>🔬 Biological Pathway Analysis</h3>
    <div class="pathway-box">
    <h4>NF-κB Inflammatory Cascade — Central Mechanism</h4>
    <p>Based on the elevated inflammatory markers in this profile, the likely activated pathway is:</p>
    <p><strong>Retrograde menstruation → HMGB1 release (DAMP) → TLR4/RAGE activation 
    → NF-κB nuclear translocation → IL-6 + TNF-α transcription → miR-21 upregulation 
    → PTEN/PDCD4 suppression → ectopic cell survival & proliferation</strong></p>
    <p>Concurrently, <strong>loss of miR-141 and miR-200b</strong> removes suppression of 
    ZEB1/ZEB2 transcription factors, enabling epithelial-mesenchymal transition (EMT) and 
    invasion of ectopic endometrial cells into peritoneal tissue.</p>
    <p><strong>miR-451 downregulation</strong> is associated with increased oxidative stress 
    response and altered macrophage polarization in the peritoneal microenvironment.</p>
    </div>
    </div>
    """, unsafe_allow_html=True)

    # Final recommendation
    rec_color = {"Low": "#d4edda", "Moderate": "#fff3cd", "High": "#f8d7da"}[category]
    rec_border = {"Low": "#28a745", "Moderate": "#ffc107", "High": "#dc3545"}[category]
    rec_full = {
        "Low": """
        **Low Risk — Routine Follow-up**

        The biomarker profile and symptom questionnaire suggest a low probability of endometriosis. 
        Recommend routine gynecological follow-up in 12 months. Patient should be advised to return 
        sooner if symptoms worsen or new symptoms (pelvic pain, painful intercourse) develop.

        *Note: This tool is a screening aid only. Clinical judgment supersedes algorithmic output.*
        """,
        "Moderate": """
        **Moderate Risk — Enhanced Monitoring**

        Several biomarkers and/or clinical factors suggest an elevated risk profile. 
        Recommend specialist consultation within 3–6 months for thorough pelvic examination, 
        transvaginal ultrasound, and consideration of diagnostic laparoscopy.

        *Note: This tool is a screening aid only. Clinical judgment supersedes algorithmic output.*
        """,
        "High": """
        **High Risk — Urgent Specialist Referral**

        The biomarker profile combined with clinical history strongly suggests an elevated probability 
        of endometriosis. **Urgent referral to a gynecologist** is recommended for:
        - Diagnostic laparoscopy (gold standard)
        - Transvaginal ultrasound
        - CA-125 repeat testing
        - Pain management plan

        *Note: This tool is a risk stratification aid. Definitive diagnosis requires clinical evaluation 
        and laparoscopic confirmation. This report should be given to the treating gynecologist.*
        """,
    }[category]

    st.markdown(
        f"""<div style="background:{rec_color};border-left:5px solid {rec_border};
        border-radius:10px;padding:1.2rem 1.5rem;margin-top:1rem;">""",
        unsafe_allow_html=True
    )
    st.markdown(rec_full)
    st.markdown("</div>", unsafe_allow_html=True)

    # Algorithm transparency
    with st.expander("🔢 Algorithm Transparency — How the Score Was Calculated"):
        st.markdown("""
        **This tool uses a transparent weighted scoring algorithm, not machine learning.**

        **Step 1 — Biomarker normalization:**
        Each biomarker value is normalized to a 0–1 scale using:
        - `score = (patient_value – healthy_mean) / (endo_mean – healthy_mean)` for upregulated markers
        - `score = (healthy_mean – patient_value) / (healthy_mean – endo_mean)` for downregulated markers

        **Step 2 — Weighted biomarker score:**
        `biomarker_score = Σ (normalized_score × biomarker_weight) / Σ weights`

        **Step 3 — Questionnaire score:**
        `questionnaire_score = Σ (factor_weight × presence) / Σ weights`

        **Step 4 — Combined score:**
        `total_score = (0.65 × biomarker_score + 0.35 × questionnaire_score) × 100`

        **Thresholds:** Low < 35 | Moderate 35–64 | High ≥ 65
        """)
        st.dataframe(
            REFERENCE_DB[["Biomarker", "Unit", "Healthy_mean", "Endo_mean", "Weight", "Direction"]],
            use_container_width=True
        )

    # Download report as CSV
    st.markdown("---")
    report_data = {
        "Patient": [name],
        "Total_Score": [total_score],
        "Risk_Category": [category],
        "Biomarker_Score": [round(bm_score_display if 'bm_score_display' in dir() else 0, 1)],
        "Questionnaire_Score": [round(q_score, 1)],
    }
    for bm in REFERENCE_DB["Biomarker"]:
        report_data[bm] = [bm_vals.get(bm, "")]
    for k in QUESTIONNAIRE_WEIGHTS:
        report_data[k] = [q_vals.get(k, False)]

    report_df = pd.DataFrame(report_data)
    csv = report_df.to_csv(index=False)

    st.download_button(
        label="⬇️ Download Report as CSV",
        data=csv,
        file_name=f"endomap_report_{name.replace(' ', '_')}.csv",
        mime="text/csv"
    )

    st.markdown("""
    <div class="disclaimer" style="margin-top:1rem;">
    ⚠️ <strong>Important:</strong> EndoTrack is a <em>proof-of-concept research tool</em> built 
    for a 48-hour biohackathon. Reference values are literature-curated placeholders. 
    This report does <strong>not constitute a medical diagnosis</strong>. 
    Always consult a qualified gynecologist for clinical decision-making.
    Theme: <em>Genomic Architecture of Disease</em> · EndoTrack · Biohackathon MVP
    </div>
    """, unsafe_allow_html=True)