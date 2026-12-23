import streamlit as st

from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain
from pipeline import get_text

st.set_page_config(page_title="Research Desk", page_icon="🔎", layout="centered")


def to_text(output) -> str:
    """Handles both plain strings and message objects from the chains."""
    return get_text(output) if hasattr(output, "content") else str(output)


def run_with_progress(topic: str) -> dict:
    """Same four steps as pipeline.py, with live status boxes."""
    state = {}

    with st.status("Search agent is finding sources", expanded=False) as status:
        result = build_search_agent().invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        state["search_results"] = get_text(result["messages"][-1])
        st.markdown(state["search_results"])
        status.update(label="Search finished", state="complete")

    with st.status("Reader agent is scraping the best source", expanded=False) as status:
        result = build_reader_agent().invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results']}"
            )]
        })
        state["scraped_content"] = get_text(result["messages"][-1])
        st.markdown(state["scraped_content"])
        status.update(label="Reading finished", state="complete")

    with st.status("Writer is drafting the report") as status:
        research = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
        )
        state["report"] = to_text(writer_chain.invoke({"topic": topic, "research": research}))
        status.update(label="Report written", state="complete")

    with st.status("Critic is reviewing the report") as status:
        state["feedback"] = to_text(critic_chain.invoke({"report": state["report"]}))
        status.update(label="Review finished", state="complete")

    return state


st.title("Research Desk")
st.write("Enter a topic. Four agents will search, read, write and review it for you.")

with st.form("research_form"):
    topic = st.text_input("Research topic", placeholder="e.g. Solid-state batteries in 2026")
    submitted = st.form_submit_button("Start research", type="primary")

if submitted:
    if not topic.strip():
        st.warning("Type a topic first, then start the research.")
    else:
        st.session_state.pop("results", None)
        try:
            st.session_state.results = run_with_progress(topic.strip())
            st.session_state.topic = topic.strip()
        except Exception as error:
            st.error(f"The research stopped: {error}")

# Results are kept in session_state so they survive reruns (e.g. after a download)
if "results" in st.session_state:
    results = st.session_state.results
    st.subheader(st.session_state.topic)

    report_tab, review_tab, search_tab, scraped_tab = st.tabs(
        ["Report", "Critic review", "Search results", "Scraped content"]
    )
    with report_tab:
        st.markdown(results["report"])
        st.download_button(
            "Download report",
            data=results["report"],
            file_name="research_report.md",
            mime="text/markdown",
        )
    with review_tab:
        st.markdown(results["feedback"])
    with search_tab:
        st.markdown(results["search_results"])
    with scraped_tab:
        st.markdown(results["scraped_content"])
