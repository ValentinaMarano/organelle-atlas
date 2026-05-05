import streamlit as st

st.set_page_config(
    page_title="Organelle Atlas",
    page_icon="",
    layout="wide",
)

TEAL   = "#0D869B"
ORANGE = "#E66F02"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=DM+Serif+Display:ital@0;1&display=swap');

html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
    background-color: #F7F4EF;
}}

.block-container {{
    padding-top: 2rem;
    padding-bottom: 4rem;
    max-width: 960px;
}}

/* Top bar */
.top-bar {{
    width: 100%;
    height: 5px;
    background: linear-gradient(90deg, {TEAL}, {ORANGE});
    margin-bottom: 2rem;
    border-radius: 2px;
}}

/* Header */
.header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.5rem;
}}

.site-title {{
    font-family: 'DM Serif Display', serif;
    font-size: clamp(2rem, 5vw, 3rem);
    color: #1a1a1a;
    line-height: 1.1;
}}
.site-title span {{ color: {TEAL}; }}

.site-sub {{
    font-size: 1rem;
    color: #666;
    font-weight: 300;
    margin-bottom: 0.5rem;
    line-height: 1.6;
}}

/* Tag eyebrow */
.eyebrow {{
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: {ORANGE};
    margin-bottom: 0.5rem;
}}

/* Method box */
.method-box {{
    background: white;
    border: 1.5px solid {TEAL};
    border-radius: 12px;
    padding: 20px 28px;
    margin: 2rem 0;
    display: flex;
    align-items: center;
    gap: 20px;
}}
.method-icon {{ font-size: 2rem; }}
.method-text {{
    font-size: 0.9rem;
    color: #444;
    line-height: 1.7;
}}
.method-text strong {{ color: {TEAL}; }}

/* Project cards */
.cards-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
    margin-top: 1rem;
}}

.project-card {{
    background: white;
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid #e0ddd8;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    transition: box-shadow 0.2s;
}}

.project-card:hover {{
    box-shadow: 0 6px 24px rgba(0,0,0,0.10);
}}

.card-header {{
    padding: 20px 24px 14px;
    border-bottom: 1px solid #f0ede8;
}}

.card-accent {{
    height: 4px;
    border-radius: 0;
    margin: -20px -24px 14px;
}}
.accent-teal  {{ background: {TEAL}; }}
.accent-orange {{ background: {ORANGE}; }}

.card-icon {{ font-size: 2rem; margin-bottom: 8px; }}

.card-title {{
    font-family: 'DM Serif Display', serif;
    font-size: 1.4rem;
    color: #1a1a1a;
    margin-bottom: 4px;
}}
.card-title.teal   {{ color: {TEAL}; }}
.card-title.orange {{ color: {ORANGE}; }}

.card-sub {{
    font-size: 0.82rem;
    color: #888;
    margin-bottom: 10px;
}}

.card-body {{
    padding: 16px 24px;
    font-size: 0.88rem;
    color: #555;
    line-height: 1.65;
}}

.module-list {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin: 14px 0 4px;
}}

.module-tag {{
    font-size: 0.75rem;
    font-weight: 500;
    padding: 3px 10px;
    border-radius: 20px;
}}
.tag-teal   {{ background: {TEAL}22; color: {TEAL}; border: 1px solid {TEAL}44; }}
.tag-orange {{ background: {ORANGE}22; color: {ORANGE}; border: 1px solid {ORANGE}44; }}
.tag-grey   {{ background: #88888818; color: #888; border: 1px solid #88888833; font-style: italic; }}

.card-btn {{
    display: inline-block;
    margin: 12px 24px 20px;
    padding: 9px 22px;
    border-radius: 8px;
    font-size: 0.85rem;
    font-weight: 600;
    text-decoration: none;
    cursor: pointer;
}}
.btn-teal   {{ background: {TEAL}; color: white; }}
.btn-coming {{ background: #f0ede8; color: #aaa; cursor: default; }}

/* Footer */
.footer {{
    margin-top: 4rem;
    padding-top: 1.5rem;
    border-top: 1px solid #e0ddd8;
    font-size: 0.78rem;
    color: #aaa;
    text-align: center;
    line-height: 2;
}}
.footer a {{ color: {TEAL}; text-decoration: none; font-weight: 500; }}
</style>
""", unsafe_allow_html=True)

# ── Top bar ───────────────────────────────────────────────────────────────────
st.markdown('<div class="top-bar"></div>', unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
col_title, col_logo = st.columns([4, 1])
with col_title:
    st.markdown('<div class="eyebrow">TIGEM</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="site-title">Organelle <span>Atlas</span></div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="site-sub">
        A proteomics resource mapping organelle remodelling across disease contexts.<br>
        Built on <strong>organelle fractionation</strong>, <strong>mass spectrometry</strong>
        and <strong>Protein Correlation Profiling (PCP)</strong>.
    </div>
    """, unsafe_allow_html=True)

with col_logo:
    # Logo TIGEM — se disponibile
    import os
    if os.path.exists("data/tigem_logo.png"):
        st.image("data/tigem_logo.png", width=140)

# ── Method box ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="method-box">
    <div class="method-icon"></div>
    <div class="method-text">
        <strong>Our approach:</strong> we combine density gradient organelle fractionation,
        quantitative LC-MS/MS proteomics and Protein Correlation Profiling (PCP) to map
        the subcellular landscape of human cells in health and disease.
    </div>
</div>
""", unsafe_allow_html=True)

# ── Project cards ─────────────────────────────────────────────────────────────
st.markdown("### Explore the data")

st.markdown(f"""
<div class="cards-grid">

  <!-- CORONAVIRUS -->
  <div class="project-card">
    <div class="card-header">
      <div class="card-accent accent-teal"></div>
      <div class="card-icon"></div>
      <div class="card-title teal">Coronavirus Infection</div>
      <div class="card-sub">HCoV-OC43 · SARS-CoV-2 · Cortese Lab</div>
      <div style="font-size:0.87rem; color:#555; line-height:1.6;">
        Organelle proteome remodelling during β-coronavirus infection.
        773 host proteins relocalize upon infection, revealing dependency
        and restriction factors and a novel viral replication organelle signature.
      </div>
      <div class="module-list">
        <span class="module-tag tag-teal">Traslocome</span>
        <span class="module-tag tag-teal">Phenotypic Screen</span>
        <span class="module-tag tag-teal">Replicome</span>
      </div>
    </div>
    <a class="card-btn btn-teal"
       href="https://organelle-atlas-vm-corteselab.streamlit.app"
       target="_blank">
      → Explore
    </a>
  </div>

  <!-- GENETIC DISEASES -->
  <div class="project-card">
    <div class="card-header">
      <div class="card-accent accent-orange"></div>
      <div class="card-icon"></div>
      <div class="card-title orange">Genetic Diseases</div>
      <div class="card-sub">Lysosomal Disorders · Interprogram Project</div>
      <div style="font-size:0.87rem; color:#555; line-height:1.6;">
        Applying organelle proteomics to rare genetic diseases affecting
        lysosomal function. Part of the Interprogram Project
        <em>"Study of Lysosome Function in Health and Diseases"</em>.
      </div>
      <div class="module-list">
        <span class="module-tag tag-orange">Wolman Disease</span>
        <span class="module-tag tag-grey">More coming soon...</span>
      </div>
    </div>
    <span class="card-btn btn-coming">Coming soon</span>
  </div>

</div>
""", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="footer">
    <a href="https://www.tigem.it/research/research-faculty/cortese" target="_blank"></a>
    · TIGEM, Naples · 2026
    <br>
    Valentina Marano
</div>
""", unsafe_allow_html=True)
