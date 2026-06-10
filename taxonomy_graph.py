import networkx as nx

def build_taxonomy_graph(df):

    G = nx.Graph()

    for _, row in df.iterrows():

        task = row["Task"]
        approach = row["Approach"]
        method = row["Method"]

        G.add_edge(task, approach)
        G.add_edge(approach, method)

    return G