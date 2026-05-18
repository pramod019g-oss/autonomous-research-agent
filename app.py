import streamlit as st
from dotenv import load_dotenv
from researcher import run_research

load_dotenv()

st.set_page_config(page_title="Autonomous Research Agent", page_icon="🔬", layout="wide")
st.title("🔬 Autonomous Research Agent")
st.caption("Give it a topic — it plans, searches, reads, and writes a full research report")

with st.sidebar:
    st.header("⚙️ Settings")
    depth = st.selectbox("Research Depth", ["Quick (3 searches)", "Standard (5 searches)", "Deep (8 searches)"])
    depth_map = {"Quick (3 searches)": 3, "Standard (5 searches)": 5, "Deep (8 searches)": 8}
    max_searches = depth_map[depth]

    st.markdown("---")
    st.markdown("**Agent Loop:**")
    st.markdown("1. 🧠 Plan research questions")
    st.markdown("2. 🔍 Search for each question")
    st.markdown("3. 📖 Read and extract insights")
    st.markdown("4. 📝 Synthesize final report")

topic = st.text_input(
    "🔬 Research Topic",
    placeholder="e.g. Latest advances in RAG systems for enterprise AI"
)

if st.button("🚀 Start Research", use_container_width=True, disabled=not topic):
    progress = st.progress(0, text="Starting research agent...")
    status_box = st.empty()
    log_box = st.empty()

    logs = []

    def update(msg, pct):
        logs.append(f"✅ {msg}")
        progress.progress(pct, text=msg)
        log_box.markdown("\n".join(logs))

    result = run_research(topic, max_searches, update)

    progress.progress(100, text="Research complete!")

    st.markdown("---")

    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Questions Generated", result["questions_count"])
    col2.metric("Searches Performed", result["searches_count"])
    col3.metric("Insights Extracted", result["insights_count"])
    col4.metric("Report Sections", result["sections_count"])

    st.markdown("---")

    # Tabs
    tab1, tab2, tab3 = st.tabs(["📝 Full Report", "🔍 Research Questions", "💡 Raw Insights"])

    with tab1:
        st.markdown(result["report"])
        st.download_button(
            "📥 Download Report",
            result["report"],
            file_name=f"research_{topic[:30].replace(' ', '_')}.md",
            mime="text/markdown"
        )

    with tab2:
        for i, q in enumerate(result["questions"], 1):
            st.markdown(f"**{i}.** {q}")

    with tab3:
        for i, insight in enumerate(result["insights"], 1):
            with st.expander(f"Insight #{i}"):
                st.markdown(insight)
