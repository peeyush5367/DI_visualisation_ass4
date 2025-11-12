import pandas as pd
import networkx as nx
import plotly.graph_objects as go

# Load dataset
df = pd.read_csv("ASSIGNMENT4/social_network.csv")

# Create graph from edge list
G = nx.from_pandas_edgelist(df, "Source", "Target", edge_attr=True)

# Generate layout positions for nodes
pos = nx.spring_layout(G)

# Extract edge coordinates
edge_x, edge_y = [], []
for edge in G.edges():
    x0, y0 = pos[edge[0]]
    x1, y1 = pos[edge[1]]
    edge_x += [x0, x1, None]
    edge_y += [y0, y1, None]

# Create edge trace
edge_trace = go.Scatter(
    x=edge_x,
    y=edge_y,
    line=dict(width=1, color='gray'),
    hoverinfo='none',
    mode='lines'
)

# Extract node coordinates
node_x, node_y = [], []
for node in G.nodes():
    x, y = pos[node]
    node_x.append(x)
    node_y.append(y)

# Create node trace
node_trace = go.Scatter(
    x=node_x,
    y=node_y,
    mode='markers+text',
    text=list(G.nodes()),
    hoverinfo='text',
    marker=dict(size=15, color='skyblue', line_width=2)
)

# Create final figure
fig = go.Figure(
    data=[edge_trace, node_trace],
    layout=go.Layout(
        title="Interactive Social Network Visualization",
        showlegend=False,
        hovermode='closest'
    )
)

# Show plot
fig.show()
