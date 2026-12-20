# =============================================================
# FILE: core/agent.py
# PURPOSE: Defines the SmartCampusAgent — an AI agent that
#          intelligently navigates the campus using A* search.
#
# VIVA NOTE:
#   This is a Goal-Based Agent.
#   It perceives the environment (campus graph + blocked paths),
#   reasons using A*, and acts by choosing the best available path.
#   If the direct path is blocked, it automatically finds an alternative.
# =============================================================

from algorithms.astar import astar  # Our A* implementation


class SmartCampusAgent:
    """
    An intelligent agent that navigates Abasyn University campus.

    Agent Properties (PEAS Model):
    - Performance Measure: Shortest travel cost path
    - Environment: Campus graph with nodes, edges, blocked paths
    - Actuators: Path selection decision
    - Sensors: Graph structure, blocked paths, node positions

    Decision-Making Behavior:
    - If path from start to goal exists → returns shortest path via A*
    - If no path found → reports failure (all routes blocked)
    """

    def __init__(self, graph, positions, blocked_edges):
        """
        Initializes the agent with knowledge of the campus.

        Parameters:
            graph (nx.Graph): The campus graph (with blocked paths removed)
            positions (dict): Node coordinates {name: (x, y)}
            blocked_edges (list): List of blocked (u, v, reason) tuples
        """
        self.graph = graph
        self.positions = positions
        self.blocked_edges = blocked_edges
        print("[AGENT] SmartCampusAgent initialized and ready.")

    def navigate(self, start, goal):
        """
        Main navigation method. Uses A* to find the best path.
        Simulates intelligent decision-making.

        Decision Logic:
        1. Validate start and goal are valid campus locations
        2. Check if they are same location
        3. Run A* on the available (non-blocked) graph
        4. If A* finds a path → return it with total cost
        5. If A* fails → inform user (no route available)

        Parameters:
            start (str): Starting location name
            goal (str): Destination location name

        Returns:
            dict: {
                'success': bool,
                'path': list of node names,
                'total_cost': int,
                'message': str description
            }
        """

        print(f"\n[AGENT] Navigation request: {start} → {goal}")

        # --- Step 1: Validate locations ---
        if start not in self.graph.nodes:
            return {
                'success': False,
                'path': [],
                'total_cost': 0,
                'message': f"Error: '{start}' is not a valid campus location."
            }

        if goal not in self.graph.nodes:
            return {
                'success': False,
                'path': [],
                'total_cost': 0,
                'message': f"Error: '{goal}' is not a valid campus location."
            }

        # --- Step 2: Same location check ---
        if start == goal:
            return {
                'success': True,
                'path': [start],
                'total_cost': 0,
                'message': f"You are already at {start}!"
            }

        # --- Step 3: Run A* Search ---
        print(f"[AGENT] Running A* search...")
        path = astar(self.graph, start, goal, self.positions)

        # --- Step 4: Path found ---
        if path:
            total_cost = self._calculate_cost(path)
            blocked_info = self._check_blocked_relevance(start, goal)

            message = f"Optimal path found with total cost: {total_cost}"
            if blocked_info:
                message += f"\n[Note] Some paths were blocked: {blocked_info}. Agent chose alternative route."

            print(f"[AGENT] Path found: {' → '.join(path)} | Cost: {total_cost}")
            return {
                'success': True,
                'path': path,
                'total_cost': total_cost,
                'message': message
            }

        # --- Step 5: No path found ---
        print(f"[AGENT] No path available from {start} to {goal}.")
        return {
            'success': False,
            'path': [],
            'total_cost': 0,
            'message': f"No route available from {start} to {goal}.\nAll paths may be blocked or disconnected."
        }

    def _calculate_cost(self, path):
        """
        Calculates the total travel cost of a given path.

        Parameters:
            path (list): Ordered list of node names

        Returns:
            int: Total cost of traversing the path
        """
        total = 0
        for i in range(len(path) - 1):
            edge_data = self.graph[path[i]][path[i + 1]]
            total += edge_data.get('weight', 1)
        return total

    def _check_blocked_relevance(self, start, goal):
        """
        Returns a string describing blocked paths related to this journey.
        Used to inform the user about obstacles the agent avoided.

        Parameters:
            start (str): Starting location
            goal (str): Destination

        Returns:
            str: Description of relevant blocked paths, or empty string
        """
        if not self.blocked_edges:
            return ""

        blocked_info_list = []
        for u, v, reason in self.blocked_edges:
            blocked_info_list.append(f"{u}↔{v} ({reason})")

        return ", ".join(blocked_info_list)

    def get_blocked_paths_info(self):
        """
        Returns human-readable list of all blocked paths.

        Returns:
            list: Strings describing each blocked path
        """
        if not self.blocked_edges:
            return ["No paths currently blocked."]
        return [f"{u} ↔ {v} — Reason: {reason}" for u, v, reason in self.blocked_edges]
