import streamlit as st
from taxonomy_loader import load_taxonomy
from taxonomy_stats import count_methods
from taxonomy_graph import build_taxonomy_graph
import networkx as nx
import plotly.graph_objects as go

# ------------------------
# PAGE CONFIG
# ------------------------

st.set_page_config(
    page_title="XAI Taxonomy Explorer",
    layout="wide"
)

# ------------------------
# LOAD DATA
# ------------------------

df = load_taxonomy()

# ------------------------
# HEADER
# ------------------------

st.title("🔍 XAI Taxonomy Explorer")

st.write("Dataset Loaded Successfully")

# ------------------------
# SIDEBAR FILTERS
# ------------------------

st.sidebar.header("Filters")

task = st.sidebar.selectbox(
    "Task",
    ["All"] + sorted(df["Task"].unique().tolist())
)

scope = st.sidebar.selectbox(
    "Scope",
    ["All"] + sorted(df["Scope"].unique().tolist())
)

approach = st.sidebar.selectbox(
    "Approach",
    ["All"] + sorted(df["Approach"].unique().tolist())
)

# ------------------------
# FILTER DATA
# ------------------------

filtered_df = df.copy()

if task != "All":
    filtered_df = filtered_df[
        filtered_df["Task"] == task
    ]

if scope != "All":
    filtered_df = filtered_df[
        filtered_df["Scope"] == scope
    ]

if approach != "All":
    filtered_df = filtered_df[
        filtered_df["Approach"] == approach
    ]

# ------------------------
# RESULTS
# ------------------------

st.subheader("Filtered Results")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ------------------------
# METRIC
# ------------------------

st.metric(
    "Methods Found",
    count_methods(filtered_df)
)
st.sidebar.markdown("---")

selected_method = st.sidebar.selectbox(
    "Select XAI Method",
    sorted(filtered_df["Method"].unique())
)

method_data = df[
    df["Method"] == selected_method
].iloc[0]

st.markdown("---")

st.subheader("Method Intelligence Panel")

col1, col2 = st.columns(2)

with col1:

    st.write("### Strengths")
    st.success(
        method_data["Strengths"]
    )

    st.write("### Best For")
    st.info(
        method_data["Best_For"]
    )

with col2:

    st.write("### Limitations")
    st.warning(
        method_data["Limitations"]
    )

    st.write("### Model Type")
    st.write(
        method_data["Model_Type"]
    )
    st.markdown("---")

st.subheader("Taxonomy Overview")

task_counts = (
    filtered_df["Task"]
    .value_counts()
    .reset_index()
)

task_counts.columns = [
    "Task",
    "Count"
]

st.bar_chart(
    task_counts.set_index("Task")
)
st.markdown("---")

st.subheader("Taxonomy Relationship Graph")

G = build_taxonomy_graph(filtered_df)

pos = nx.spring_layout(
    G,
    seed=42
)

edge_x = []
edge_y = []

for edge in G.edges():

    x0, y0 = pos[edge[0]]
    x1, y1 = pos[edge[1]]

    edge_x.extend([x0, x1, None])
    edge_y.extend([y0, y1, None])

edge_trace = go.Scatter(
    x=edge_x,
    y=edge_y,
    mode="lines",
    hoverinfo="none"
)

node_x = []
node_y = []

for node in G.nodes():

    x, y = pos[node]

    node_x.append(x)
    node_y.append(y)

node_trace = go.Scatter(
    x=node_x,
    y=node_y,
    mode="markers+text",
    text=list(G.nodes()),
    textposition="top center"
)

fig = go.Figure(
    data=[
        edge_trace,
        node_trace
    ]
)

st.plotly_chart(
    fig,
    use_container_width=True
)