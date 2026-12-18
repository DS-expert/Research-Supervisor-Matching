import streamlit as st
from fol_engine import FOLEngine
import os

# Page configuration
st.set_page_config(
    page_title="Research Supervisor Matching - FOL",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Research Supervisor Matching using First-Order Logic")
st.markdown("### Knowledge Representation & Reasoning Project")

# --------------------------
# Load the FOL Engine (only once)
# --------------------------
@st.cache_resource
def load_engine():
    engine = FOLEngine()
    kb_path = "data/knowledge_base.pl"
    
    if not os.path.exists(kb_path):
        st.error("Knowledge Base file not found! Please generate it first.")
        return None
    
    engine.load_kb(kb_path)

    # Add rules
    engine.add_rule(
        "WorksOn(Author, Topic)",
        ["Authored(Work, Author)", "HasConcept(Work, Topic, Score)"]
    )
    engine.add_rule(
        "PotentialSupervisor(Author, Topic)",
        ["WorksOn(Author, Topic)"]
    )
    engine.add_rule(
        "ExpertIn(Author, Topic)",
        ["WorksOn(Author, Topic)"]
    )
    engine.add_rule(
        "RecommendedSupervisor(Author, Topic)",
        ["PotentialSupervisor(Author, Topic)"]
    )
    return engine

engine = load_engine()

if engine is None:
    st.stop()

st.success("Knowledge Base loaded successfully (437 facts)")

# --------------------------
# Sidebar - Example Queries
# --------------------------
st.sidebar.header("📌 Example Queries")

example_queries = {
    "Potential Supervisors for Knowledge Representation": 
        'PotentialSupervisor(Author, "Knowledge representation and reasoning")',
    
    "Authors working on Knowledge Representation": 
        'WorksOn(Author, "Knowledge representation and reasoning")',
    
    "Potential Supervisors for Knowledge Graph": 
        'PotentialSupervisor(Author, "Knowledge graph")',
    
    "Potential Supervisors for Epistemology": 
        'PotentialSupervisor(Author, "Epistemology")',
    
    "All Authors": 
        'Author(X, Y)',
    
    "Works related to Knowledge Representation": 
        'HasConcept(Work, "Knowledge representation and reasoning", Score)'
}

selected_example = st.sidebar.selectbox("Choose an example query:", list(example_queries.keys()))

if st.sidebar.button("Load Example Query"):
    st.session_state.query_input = example_queries[selected_example]

# --------------------------
# Main Query Interface
# --------------------------
st.subheader("Enter FOL Query")

query = st.text_input(
    "Query:",
    value=st.session_state.get("query_input", 'PotentialSupervisor(Author, "Knowledge representation and reasoning")'),
    help="Example: PotentialSupervisor(Author, \"Knowledge representation and reasoning\")"
)

col1, col2 = st.columns([1, 5])
with col1:
    run_button = st.button("Run Query", type="primary")

# --------------------------
# Execute Query
# --------------------------
if run_button and query:
    with st.spinner("Reasoning..."):
        # Capture the output of engine.query
        import io
        import sys

        old_stdout = sys.stdout
        sys.stdout = buffer = io.StringIO()

        results = engine.query(query, show_trace=True)

        sys.stdout = old_stdout
        output = buffer.getvalue()

    st.subheader("Results")
    
    if not results:
        st.warning("No solutions found.")
    else:
        st.success(f"Found {len(results)} solution(s)")

        for i, (binding, trace) in enumerate(results, 1):
            with st.expander(f"Solution {i}", expanded=(i <= 3)):
                st.markdown("**Bindings:**")
                for var, val in binding.items():
                    st.write(f"- `{var}` = `{val}`")

                st.markdown("**Proof Trace:**")
                for step in trace:
                    st.markdown(f"- {step}")

# --------------------------
# Footer
# --------------------------
st.markdown("---")
st.caption("KRR Project | Research Supervisor Matching using First-Order Logic")