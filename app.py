from html import escape
from importlib import import_module
from io import BytesIO
from pathlib import Path
import re
import time

import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent
PIPELINE_FOLDERS = ("pipeline", "pipelines", "piepline")


def load_pipeline():
    for folder in PIPELINE_FOLDERS:
        if (PROJECT_DIR / "src" / folder / "pipeline.py").is_file():
            return import_module(f"src.{folder}.pipeline").run_research_pipeline

    raise ModuleNotFoundError("No local pipeline.py found", name="src.pipeline")


def build_report_pdf(report: str) -> bytes:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate

    output = BytesIO()
    styles = getSampleStyleSheet()
    sections = []

    for line in report.splitlines():
        line = line.strip()
        if not line:
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        style = "BodyText"
        if heading:
            level, line = heading.groups()
            style = "Title" if len(level) == 1 else f"Heading{min(len(level) - 1, 3)}"
        elif line.startswith(("- ", "* ")):
            line = f"• {line[2:]}"

        line = re.sub(r"\[([^\]]+)\]\((https?://[^\s)]+)\)", r"\1 (\2)", line)
        line = re.sub(r"\*\*(.+?)\*\*|`([^`]+)`", lambda match: match[1] or match[2], line)
        sections.append(Paragraph(escape(line), styles[style]))

    if not sections:
        sections.append(Paragraph("No report text was generated.", styles["BodyText"]))
    SimpleDocTemplate(output, pagesize=A4, title="Research report").build(sections)
    return output.getvalue()


# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: #edf3ff;
}

.stApp {
    background: #07111f;
    background-image:
        radial-gradient(circle at top left, rgba(0,191,255,0.14), transparent 32%),
        radial-gradient(circle at bottom right, rgba(124,58,237,0.12), transparent 30%),
        linear-gradient(180deg, #07111f 0%, #0a1729 100%);
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 4rem; max-width: 1200px; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 0 2.5rem;
    position: relative;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #38bdf8;
    margin-bottom: 1rem;
    opacity: 0.9;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 6vw, 5rem);
    font-weight: 800;
    line-height: 1.0;
    letter-spacing: -0.03em;
    color: #f8fbff;
    margin: 0 0 1rem;
}
.hero h1 span {
    background: linear-gradient(135deg, #38bdf8, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    font-size: 1.05rem;
    font-weight: 300;
    color: #b5c3d9;
    max-width: 520px;
    margin: 0 auto;
    line-height: 1.65;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(56,189,248,0.35), transparent);
    margin: 2rem 0;
}

/* ── Input card ── */
.input-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(56,189,248,0.18);
    border-radius: 22px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    backdrop-filter: blur(14px);
    box-shadow: 0 10px 40px rgba(0,0,0,0.28);
}

/* ── Streamlit input overrides ── */
[data-testid="stTextInput"] [data-baseweb="input"] {
    background: #101e33 !important;
}
[data-testid="stTextInput"] input {
    background: #101e33 !important;
    border: 1px solid rgba(56,189,248,0.25) !important;
    border-radius: 12px !important;
    color: #f8fbff !important;
    -webkit-text-fill-color: #f8fbff !important;
    caret-color: #f8fbff;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.8rem 1rem !important;
    transition: all 0.2s ease !important;
}
[data-testid="stTextInput"] input::placeholder {
    color: #a6b8ce;
    -webkit-text-fill-color: #a6b8ce;
    opacity: 1;
}
[data-testid="stTextInput"] input:focus {
    border-color: #38bdf8 !important;
    box-shadow: 0 0 0 4px rgba(56,189,248,0.14) !important;
}
.stTextInput > label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #38bdf8 !important;
    font-weight: 500 !important;
}

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #38bdf8 0%, #8b5cf6 100%) !important;
    color: white !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.8rem 2.2rem !important;
    cursor: pointer !important;
    transition: all 0.18s ease !important;
    box-shadow: 0 8px 30px rgba(56,189,248,0.22) !important;
    width: 100%;
}
.stButton > button:hover {
    transform: translateY(-2px) scale(1.01) !important;
    box-shadow: 0 12px 35px rgba(56,189,248,0.32) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

.st-key-topic_suggestions .stButton > button {
    background: #14243a !important;
    border: 1px solid #41607c !important;
    color: #d8e2f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    letter-spacing: normal !important;
    padding: 0.35rem 0.7rem !important;
    width: auto;
    box-shadow: none !important;
}
.st-key-topic_suggestions .stButton > button:hover,
.st-key-topic_suggestions .stButton > button:focus-visible {
    border-color: #38bdf8 !important;
    background: #193651 !important;
    transform: none !important;
}
.suggested-topics-label {
    color: #b5c3d9;
    font-size: 0.85rem;
    margin-bottom: 0.4rem;
}

/* ── Pipeline step cards ── */
.step-card {
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
    transition: all 0.25s ease;
    backdrop-filter: blur(10px);
}
.step-card:hover {
    transform: translateY(-2px);
    border-color: rgba(56,189,248,0.18);
}
.step-card.active {
    border-color: rgba(56,189,248,0.45);
    background: rgba(56,189,248,0.06);
}
.step-card.done {
    border-color: rgba(34,197,94,0.28);
    background: rgba(34,197,94,0.05);
}
.step-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 4px;
    border-radius: 18px 0 0 18px;
    background: rgba(255,255,255,0.06);
    transition: background 0.3s;
}
.step-card.active::before { background: #38bdf8; }
.step-card.done::before   { background: #22c55e; }

.step-header {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin-bottom: 0.3rem;
}
.step-num {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.15em;
    color: #38bdf8;
    opacity: 0.85;
}
.step-title {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #f8fbff;
}
.step-status {
    margin-left: auto;
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.1em;
}
.status-waiting  { color: #64748b; }
.status-running  { color: #38bdf8; }
.status-done     { color: #22c55e; }

/* ── Result panels ── */
.st-key-research_results {
    color: #e4edf9;
}
.st-key-research_results :is([data-testid="stMarkdown"], [data-testid="stMarkdownContainer"]) {
    color: #e4edf9 !important;
    overflow-wrap: anywhere;
}
.st-key-research_results :is([data-testid="stMarkdown"], [data-testid="stMarkdownContainer"]) :is(p, li, h1, h2, h3, h4, h5, h6, blockquote, th, td) {
    color: #e4edf9 !important;
}
.st-key-research_results :is([data-testid="stMarkdown"], [data-testid="stMarkdownContainer"]) a {
    color: #7dd3fc !important;
    text-decoration: underline;
}
.st-key-research_results [data-testid="stText"] {
    color: #b5c3d9;
}
.st-key-research_results [data-testid="stExpander"] details {
    background: #101e33;
    border: 1px solid #41607c;
}
.st-key-research_results [data-testid="stExpander"] summary {
    background: #162943 !important;
    color: #edf3ff !important;
}
.st-key-research_results [data-testid="stExpander"] summary:hover,
.st-key-research_results [data-testid="stExpander"] summary:focus-visible {
    background: #203b59 !important;
}
.st-key-research_results [data-testid="stExpander"] summary p {
    color: #edf3ff !important;
}
.st-key-research_results [data-testid="stMarkdownContainer"] :is(pre, code) {
    background: #0b1729;
    color: #e4edf9;
}
.st-key-report_panel, .st-key-feedback_panel {
    padding: 1.25rem 1.5rem;
    border-radius: 18px;
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(56,189,248,0.2);
}

.panel-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
    padding-bottom: 0.7rem;
}
.panel-label.orange {
    color: #38bdf8;
    border-bottom: 1px solid rgba(56,189,248,0.15);
}
.panel-label.green {
    color: #22c55e;
    border-bottom: 1px solid rgba(34,197,94,0.15);
}

/* ── Progress text ── */
.stSpinner > div { color: #38bdf8 !important; }

/* ── Expander ── */
details {
    background: rgba(255,255,255,0.02);
    border-radius: 14px;
    padding: 0.3rem 0.8rem;
    border: 1px solid rgba(255,255,255,0.06);
}
details summary {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    color: #b5c3d9 !important;
    letter-spacing: 0.1em !important;
    cursor: pointer;
}

/* ── Section heading ── */
.section-heading {
    font-family: 'Syne', sans-serif;
    font-size: 1.35rem;
    font-weight: 700;
    color: #f8fbff;
    margin: 2rem 0 1rem;
}

/* ── Toast-style notice ── */
.notice {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #7f93ad;
    text-align: center;
    margin-top: 3rem;
    letter-spacing: 0.08em;
}
</style>
""", unsafe_allow_html=True)


# ── Helper: render a step card ────────────────────────────────────────────────
def step_card(num: str, title: str, state: str, desc: str = ""):
    status_map = {
        "waiting": ("WAITING", "status-waiting"),
        "running": ("● RUNNING", "status-running"),
        "done":    ("✓ DONE",   "status-done"),
    }

    label, cls = status_map.get(state, ("", ""))
    card_cls = {"running": "active", "done": "done"}.get(state, "")

    st.markdown(f"""
    <div class="step-card {card_cls}">
        <div class="step-header">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-status {cls}">{label}</span>
        </div>
        {"<div style='font-size:0.82rem;color:#94a3b8;margin-top:0.3rem;'>"+desc+"</div>" if desc else ""}
    </div>
    """, unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
st.session_state.setdefault("results", {})


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">Multi-Agent AI System</div>
    <h1>Researcher<span>Agent</span></h1>
    <p class="hero-sub">
        Four specialized AI agents collaborate — searching, scraping, writing,
        and critiquing — to deliver a polished research report on any topic.
    </p>
</div>

<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Layout: input left, pipeline right ───────────────────────────────────────
col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

with col_input:

    st.markdown('<div class="input-card">', unsafe_allow_html=True)

    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Roadmap for AGI development in next 5 years",
        key="topic_input",
        label_visibility="visible",
    )

    run_btn = st.button(
        "⚡ Run Research Pipeline",
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        '<p class="suggested-topics-label">Suggested topics</p>',
        unsafe_allow_html=True,
    )
    with st.container(key="topic_suggestions"):
        for suggestion in (
            "Future of LLMs in the tech industry",
            "Latest AI agents in 2026",
            "Roadmap for AGI development over the next five years",
        ):
            st.button(
                suggestion,
                on_click=st.session_state.update,
                kwargs={"topic_input": suggestion},
            )

with col_pipeline:

    st.markdown(
        '<div class="section-heading">Pipeline</div>',
        unsafe_allow_html=True
    )

    r = st.session_state.results

    def step_status(step: str) -> str:
        return "done" if step in r else "waiting"

    step_card(
        "01",
        "Search Agent",
        step_status("search_results"),
        "Gathers recent web information"
    )

    step_card(
        "02",
        "Reader Agent",
        step_status("scraped_content"),
        "Scrapes & extracts deep content"
    )

    step_card(
        "03",
        "Writer Chain",
        step_status("report"),
        "Drafts the full research report"
    )

    step_card(
        "04",
        "Critic Chain",
        step_status("feedback"),
        "Reviews & scores the report"
    )


# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    research_topic = topic.strip()
    if not research_topic:
        st.warning("Please enter a research topic first.")
    else:
        try:
            with st.spinner("Searching, reading, writing, and reviewing…"):
                results = load_pipeline()(research_topic)
        except ModuleNotFoundError as error:
            st.error(f"Python could not import: {error.name or 'unknown module'}")
            if error.name and (error.name == "src" or error.name.startswith("src.")):
                st.info("Put app.py next to main.py and run Streamlit from that folder.")
                st.code(str(PROJECT_DIR), language="text")
                st.caption("Checked src/pipeline, src/pipelines, and src/piepline for pipeline.py.")
        except Exception as error:
            st.error(f"Research could not finish ({type(error).__name__}).")
        else:
            st.session_state.results = results
            st.session_state.completed_topic = research_topic
            st.session_state.report_filename = f"research_report_{int(time.time())}.md"
            st.rerun()


# ── Results display ───────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    with st.container(key="research_results"):
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-heading">Results</div>', unsafe_allow_html=True)
        st.text(st.session_state.completed_topic)

        if "search_results" in r:
            with st.expander("🔍 Search Results"):
                st.markdown(r["search_results"])

        if "scraped_content" in r:
            with st.expander("📄 Reader Findings"):
                st.markdown(r["scraped_content"])

        if "report" in r:
            with st.container(key="report_panel"):
                st.markdown(
                    '<div class="panel-label orange">📝 Final Research Report</div>',
                    unsafe_allow_html=True,
                )
                st.markdown(r["report"])
                st.download_button(
                    label="⬇ Download Report (.md)",
                    data=r["report"],
                    file_name=st.session_state.report_filename,
                    mime="text/markdown",
                    on_click="ignore",
                )
                try:
                    pdf = build_report_pdf(r["report"])
                except ModuleNotFoundError as error:
                    if error.name != "reportlab":
                        raise
                    st.info("Install ReportLab to enable PDF downloads: `python -m pip install reportlab`.")
                else:
                    st.download_button(
                        label="⬇ Download Report (.pdf)",
                        data=pdf,
                        file_name=Path(st.session_state.report_filename).with_suffix(".pdf").name,
                        mime="application/pdf",
                        on_click="ignore",
                    )

        if "feedback" in r:
            with st.container(key="feedback_panel"):
                st.markdown(
                    '<div class="panel-label green">🧐 Critic Feedback</div>',
                    unsafe_allow_html=True,
                )
                st.markdown(r["feedback"])


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="notice">
    ResearchAgent · Powered by LangChain multi-agent pipeline · Built with Streamlit
</div>
""", unsafe_allow_html=True)
