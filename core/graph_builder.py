# =============================================================
# FILE: core/graph_builder.py
# PURPOSE: Loads campus map from JSON and builds a NetworkX graph.
#          Also loads blocked paths and removes them from the graph.
#
# VIVA NOTE:
#   We use an undirected weighted graph (nx.Graph).
#   Each node = campus location, each edge = path with travel cost.
# =============================================================

import json
import os
import networkx as nx  # Graph library


def load_campus_graph(map_path, blocked_path):
    """
    Reads campus_map.json and blocked_paths.json, then:
    1. Creates a NetworkX graph with all campus nodes and edges
    2. Removes any blocked (inaccessible) paths from the graph

    Parameters:
        map_path (str): Path to campus_map.json
        blocked_path (str): Path to blocked_paths.json

    Returns:
        tuple: (graph, positions, blocked_edges)
            graph (nx.Graph): Campus graph with blocked edges removed
            positions (dict): {node_name: (x, y)} for visualization
            blocked_edges (list): List of removed (blocked) edge tuples
    """

    # ---- Load campus map data ----
    with open(map_path, 'r') as f:
        campus_data = json.load(f)

    # ---- Load blocked paths data ----
    with open(blocked_path, 'r') as f:
        blocked_data = json.load(f)

    # ---- Build the graph ----
    G = nx.Graph()  # Undirected graph (can travel both ways)

    # Add nodes with their (x, y) position attributes
    positions = {}
    for node_name, coords in campus_data['nodes'].items():
        x = coords['x']
        y = coords['y']
        G.add_node(node_name, pos=(x, y))
        positions[node_name] = (x, y)

    # Add edges (paths) with weights (travel costs)
    for edge in campus_data['edges']:
        G.add_edge(edge['from'], edge['to'], weight=edge['cost'])

    # ---- Remove blocked paths ----
    blocked_edges = []
    for block in blocked_data['blocked']:
        u = block['from']
        v = block['to']
        reason = block.get('reason', 'Blocked')

        # Only remove if the edge actually exists
        if G.has_edge(u, v):
            G.remove_edge(u, v)
            blocked_edges.append((u, v, reason))
            print(f"[INFO] Blocked path removed: {u} ↔ {v} ({reason})")

    return G, positions, blocked_edges
