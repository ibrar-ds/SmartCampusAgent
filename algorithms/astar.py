# =============================================================
# FILE: algorithms/astar.py
# PURPOSE: Implements A* Search Algorithm for finding shortest
#          path between two locations on the campus map.
#
# VIVA NOTE:
#   A* uses f(n) = g(n) + h(n)
#   g(n) = actual cost from start to current node
#   h(n) = heuristic estimated cost from current to goal
#   We use Euclidean distance as heuristic.
# =============================================================

import heapq   # Priority queue (min-heap) for Open List
import math    # For Euclidean distance calculation


def heuristic(node_a, node_b, positions):
    """
    Calculates the Euclidean (straight-line) distance between two nodes.
    This is the h(n) — heuristic function in A*.

    Parameters:
        node_a (str): Current node name
        node_b (str): Goal node name
        positions (dict): Dictionary of node positions {name: (x, y)}

    Returns:
        float: Straight-line distance between node_a and node_b
    """
    x1, y1 = positions[node_a]
    x2, y2 = positions[node_b]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


def astar(graph, start, goal, positions):
    """
    A* Search Algorithm — finds the shortest (lowest cost) path
    from start to goal on a weighted graph.

    HOW IT WORKS (for viva):
    1. Start at the 'start' node with cost 0
    2. Use a priority queue (min-heap) sorted by f(n) = g(n) + h(n)
    3. Expand the node with lowest f(n) first
    4. If we reach the goal, reconstruct and return the path
    5. For each neighbor, calculate new g(n) and add to open list

    Parameters:
        graph (nx.Graph): Campus map as a NetworkX graph
        start (str): Starting location
        goal (str): Destination location
        positions (dict): Node positions for heuristic calculation

    Returns:
        list: Ordered list of nodes representing the shortest path,
              or empty list [] if no path exists
    """

    # --- OPEN LIST: nodes to be explored ---
    # Each item: (f_score, node_name)
    open_list = []
    heapq.heappush(open_list, (0, start))

    # --- CAME FROM: tracks the path (parent of each node) ---
    came_from = {}

    # --- G SCORE: actual cost from start to each node ---
    g_score = {node: float('inf') for node in graph.nodes}
    g_score[start] = 0

    # --- F SCORE: g + h (estimated total cost) ---
    f_score = {node: float('inf') for node in graph.nodes}
    f_score[start] = heuristic(start, goal, positions)

    # --- CLOSED SET: already fully explored nodes ---
    closed_set = set()

    while open_list:
        # Pick node with lowest f_score
        _, current = heapq.heappop(open_list)

        # GOAL REACHED — reconstruct path from came_from
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()  # Reverse to get start → goal order
            return path

        # Skip if already explored
        if current in closed_set:
            continue
        closed_set.add(current)

        # Explore all neighbors of current node
        for neighbor in graph.neighbors(current):
            if neighbor in closed_set:
                continue

            # Get the edge weight (cost) between current and neighbor
            edge_data = graph[current][neighbor]
            move_cost = edge_data.get('weight', 1)

            # Calculate new g_score via current node
            tentative_g = g_score[current] + move_cost

            # If this path to neighbor is better than previously known
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic(neighbor, goal, positions)
                heapq.heappush(open_list, (f_score[neighbor], neighbor))

    # No path found
    return []
