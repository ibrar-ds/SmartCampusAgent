# =============================================================
# FILE: main.py
# PROJECT: Smart Campus Navigation and Decision-Making Agent
# UNIVERSITY: Abasyn University, Peshawar
#
# PURPOSE:
#   Entry point for the application. Loads campus data, initializes
#   the AI agent, and launches the Tkinter GUI.
#
# HOW TO RUN:
#   python main.py
#
# VIVA SUMMARY:
#   1. Graph is built from campus_map.json using NetworkX
#   2. Blocked paths from blocked_paths.json are removed
#   3. SmartCampusAgent uses A* to find shortest paths
#   4. GUI allows user to select start/goal and view results
# =============================================================

import os
import tkinter as tk

# Import our custom modules
from core.graph_builder import load_campus_graph
from core.agent import SmartCampusAgent
from ui.gui import CampusNavigatorGUI


def main():
    """Main function — loads data, creates agent, launches GUI."""

    print("=" * 55)
    print("  Smart Campus Navigation System")
    print("  Abasyn University, Peshawar")
    print("=" * 55)

    # ---- File Paths ----
    base_dir = os.path.dirname(os.path.abspath(__file__))
    map_path = os.path.join(base_dir, "data", "campus_map.json")
    blocked_path = os.path.join(base_dir, "data", "blocked_paths.json")

    # ---- Step 1: Build Campus Graph ----
    print("\n[MAIN] Loading campus map...")
    graph, positions, blocked_edges = load_campus_graph(map_path, blocked_path)
    print(f"[MAIN] Graph loaded: {graph.number_of_nodes()} nodes, {graph.number_of_edges()} edges")

    # ---- Step 2: Initialize AI Agent ----
    print("\n[MAIN] Initializing Smart Navigation Agent...")
    agent = SmartCampusAgent(graph, positions, blocked_edges)

    # ---- Step 3: Launch GUI ----
    print("\n[MAIN] Launching GUI...\n")
    root = tk.Tk()
    icon_image = tk.PhotoImage(file=os.path.join(base_dir, "ui", "university_logo.png"))
    root.iconphoto(True, icon_image)

    # Apply a modern Tkinter theme
    style = tk.ttk.Style(root)
    style.theme_use('clam')
    style.configure("TCombobox", fieldbackground="#0f3460", background="#0f3460",
                    foreground="white", selectbackground="#e94560")

    app = CampusNavigatorGUI(root, agent, graph, positions, blocked_edges)
    root.mainloop()


if __name__ == "__main__":
    main()
