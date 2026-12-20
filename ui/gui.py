# =============================================================
# FILE: ui/gui.py
# PURPOSE: Graphical User Interface for the Smart Campus Navigation
#          system — Abasyn University Peshawar (Real Campus Map)
#
# REAL CAMPUS NODES (from actual map):
#   Gates, Parking areas, Dean Office, Civil Labs, Main Building,
#   Basement Floor, Library, Masjid, B-Ground Floor labs,
#   C/D/E Floors with all labs and classrooms
# =============================================================

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx


class CampusNavigatorGUI:
    """
    Main GUI window for the Smart Campus Navigation System.
    Based on real Abasyn University Peshawar campus layout.
    """

    def __init__(self, root, agent, graph, positions, blocked_edges):
        self.root = root
        self.agent = agent
        self.graph = graph
        self.positions = positions
        self.blocked_edges = blocked_edges

        self.root.title("Smart Campus Navigation — Abasyn University Peshawar (Civil Side)")
        self.root.geometry("800x580")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(True, False)

        self._build_ui()

    def _build_ui(self):
        # ---- HEADER ----
        header_frame = tk.Frame(self.root, bg="#16213e", pady=10)
        header_frame.pack(fill=tk.X)

        tk.Label(
            header_frame,
            text="🏫 Smart Campus Navigation — Abasyn University Peshawar",
            font=("Helvetica", 15, "bold"),
            fg="#e94560", bg="#16213e"
        ).pack()

        tk.Label(
            header_frame,
            text="Real Campus Map  |  Civil Side  |  A* Pathfinding Agent",
            font=("Helvetica", 9),
            fg="#a8dadc", bg="#16213e"
        ).pack()

        # ---- CONTROL PANEL ----
        control_frame = tk.Frame(self.root, bg="#1a1a2e", pady=15, padx=30)
        control_frame.pack(fill=tk.X)

        node_list = sorted(list(self.graph.nodes))

        # Start
        tk.Label(
            control_frame, text="📍 Start Location:",
            font=("Helvetica", 11, "bold"), fg="#a8dadc", bg="#1a1a2e"
        ).grid(row=0, column=0, padx=10, pady=6, sticky="w")

        self.start_var = tk.StringVar(value=node_list[0])
        ttk.Combobox(
            control_frame, textvariable=self.start_var,
            values=node_list, state="readonly", width=35,
            font=("Helvetica", 10)
        ).grid(row=0, column=1, padx=10, pady=6)

        # Goal
        tk.Label(
            control_frame, text="🏁 Destination:",
            font=("Helvetica", 11, "bold"), fg="#a8dadc", bg="#1a1a2e"
        ).grid(row=1, column=0, padx=10, pady=6, sticky="w")

        self.goal_var = tk.StringVar(value=node_list[-1])
        ttk.Combobox(
            control_frame, textvariable=self.goal_var,
            values=node_list, state="readonly", width=35,
            font=("Helvetica", 10)
        ).grid(row=1, column=1, padx=10, pady=6)

        # ---- BUTTONS ----
        btn_frame = tk.Frame(self.root, bg="#1a1a2e")
        btn_frame.pack(pady=5)

        tk.Button(
            btn_frame, text="🔍  Find Path", command=self._find_path,
            font=("Helvetica", 11, "bold"), bg="#e94560", fg="white",
            padx=18, pady=7, relief=tk.FLAT, cursor="hand2"
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            btn_frame, text="🗺️  Show Full Map", command=self._show_full_graph,
            font=("Helvetica", 11, "bold"), bg="#0f3460", fg="white",
            padx=18, pady=7, relief=tk.FLAT, cursor="hand2"
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            btn_frame, text="⚠️  Blocked Paths", command=self._show_blocked,
            font=("Helvetica", 11, "bold"), bg="#533483", fg="white",
            padx=18, pady=7, relief=tk.FLAT, cursor="hand2"
        ).grid(row=0, column=2, padx=10)

        # ---- RESULT BOX ----
        result_frame = tk.Frame(self.root, bg="#16213e", pady=8, padx=20)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=12)

        tk.Label(
            result_frame, text="📋 Navigation Result:",
            font=("Helvetica", 11, "bold"), fg="#a8dadc", bg="#16213e"
        ).pack(anchor="w")

        self.result_text = tk.Text(
            result_frame, height=9,
            font=("Courier", 10),
            bg="#0f3460", fg="#e2e2e2",
            relief=tk.FLAT, padx=10, pady=10, wrap=tk.WORD
        )
        self.result_text.pack(fill=tk.BOTH, expand=True, pady=5)

        self._display_result(
            "Welcome to Abasyn University Smart Navigation!\n\n"
            "This system uses the REAL campus map (Civil Side, Peshawar).\n\n"
            "Locations include: Gates, Parking, Dean Office, Civil Labs,\n"
            "Library, Masjid, All Floors (B/C/D/E), Labs, and Classrooms.\n\n"
            "Select Start and Destination, then click 'Find Path'.\n"
            "Use 'Show Full Map' to see the complete campus graph."
        )

    def _find_path(self):
        start = self.start_var.get()
        goal = self.goal_var.get()
        result = self.agent.navigate(start, goal)

        if result['success'] and len(result['path']) > 1:
            path = result['path']
            cost = result['total_cost']
            steps = "\n".join([f"  {i+1}. {node}" for i, node in enumerate(path)])

            output = (
                f"✅ PATH FOUND!\n"
                f"{'─'*52}\n"
                f"From       : {start}\n"
                f"To         : {goal}\n"
                f"Total Cost : {cost} units\n"
                f"Stops      : {len(path)} locations\n"
                f"{'─'*52}\n"
                f"Step-by-Step Route:\n{steps}\n"
                f"{'─'*52}\n"
                f"{result['message']}\n"
            )
            self._display_result(output)
            self._visualize_path(path)

        elif result['success']:
            self._display_result(result['message'])
        else:
            output = f"❌ NO PATH FOUND\n{'─'*52}\n{result['message']}\n"
            self._display_result(output)
            messagebox.showwarning("Navigation Failed", result['message'])

    def _show_full_graph(self):
        self._visualize_path(path=None)

    def _show_blocked(self):
        info = self.agent.get_blocked_paths_info()
        msg = "Current Blocked Paths on Campus:\n\n" + "\n".join(info)
        messagebox.showinfo("⚠️ Blocked Paths — Abasyn University", msg)

    def _display_result(self, text):
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, text)
        self.result_text.config(state=tk.DISABLED)

    def _visualize_path(self, path=None):
        """Draw the real Abasyn campus graph with optional path highlight."""
        fig, ax = plt.subplots(figsize=(18, 11))
        fig.patch.set_facecolor('#1a1a2e')
        ax.set_facecolor('#16213e')

        # Blocked edge set
        blocked_set = set()
        for u, v, _ in self.blocked_edges:
            blocked_set.add((u, v))
            blocked_set.add((v, u))

        # Categorize edges
        path_edge_set = set()
        if path:
            for i in range(len(path) - 1):
                path_edge_set.add((path[i], path[i+1]))
                path_edge_set.add((path[i+1], path[i]))

        normal_edges = []
        path_edges = []
        for u, v in self.graph.edges():
            if (u, v) in path_edge_set:
                path_edges.append((u, v))
            else:
                normal_edges.append((u, v))

        # Draw blocked paths (dashed red) — original positions (removed from graph)
        for (u, v, reason) in self.blocked_edges:
            if u in self.positions and v in self.positions:
                x1, y1 = self.positions[u]
                x2, y2 = self.positions[v]
                ax.plot([x1, x2], [y1, y2], 'r--', linewidth=2, alpha=0.6, zorder=1)
                mx, my = (x1+x2)/2, (y1+y2)/2
                ax.text(mx, my+0.15, "BLOCKED", fontsize=5.5,
                        color='red', ha='center', alpha=0.8)

        # Draw normal edges
        nx.draw_networkx_edges(
            self.graph, self.positions,
            edgelist=normal_edges,
            edge_color='#4a9aba', width=1.8, alpha=0.5, ax=ax
        )

        # Draw highlighted path edges
        if path_edges:
            nx.draw_networkx_edges(
                self.graph, self.positions,
                edgelist=path_edges,
                edge_color='#e94560', width=4.5, alpha=1.0, ax=ax
            )

        # Node color groups based on campus zone
        zone_colors = {
            # Gates
            "Main Gate": "#2ecc71",
            "Male Gate": "#27ae60",
            "Female Gate": "#1abc9c",
            # Parking
            "Bike Parking": "#95a5a6",
            "Car Parking": "#7f8c8d",
            "Faculty Parking": "#bdc3c7",
            # Admin zone
            "Dean Office": "#3498db",
            "Civil Labs": "#2980b9",
            # Main building
            "Ground Floor (Main Building)": "#9b59b6",
            "Basement Floor A": "#8e44ad",
            "Library": "#6c3483",
            "Main Hall": "#7d3c98",
            "Masjid": "#d35400",
            "Civil Admin Office": "#e67e22",
            # B Floor
            "B Ground Floor (B1-B9)": "#9b59b6",
            "UGC Lab": "#7f8c8d",
            "Chemical Lab": "#7f8c8d",
            "Canteen": "#e74c3c",
            "Faculty Offices": "#1a5276",
            # C Floor
            "C Floor": "#16a085",
            "C Classes (C1-C4)": "#148f77",
            # D Floor
            "D Floor": "#d68910",
            "Software Lab": "#f39c12",
            "Programming Lab": "#f39c12",
            "Networking Lab": "#f39c12",
            "D Classes (D1-D4)": "#d4ac0d",
            "HOD Office": "#b7950b",
            # E Floor
            "E Floor": "#cb4335",
            "Cyber Security Lab": "#e74c3c",
            "Data Science Lab": "#e74c3c",
            "DLD Lab": "#e74c3c",
            "E Classes (E1-E14)": "#c0392b",
        }

        node_colors = []
        node_sizes = []
        for node in self.graph.nodes:
            if path and node == path[0]:
                node_colors.append('#00ff88')
                node_sizes.append(900)
            elif path and node == path[-1]:
                node_colors.append('#ff4444')
                node_sizes.append(900)
            elif path and node in path:
                node_colors.append('#ffaa00')
                node_sizes.append(700)
            else:
                node_colors.append(zone_colors.get(node, '#0f3460'))
                node_sizes.append(500)

        nx.draw_networkx_nodes(
            self.graph, self.positions,
            node_color=node_colors,
            node_size=node_sizes, ax=ax, alpha=0.9
        )

        # Labels with small font for dense graph
        nx.draw_networkx_labels(
            self.graph, self.positions,
            font_size=6, font_color='white',
            font_weight='bold', ax=ax
        )

        # Edge weight labels
        edge_labels = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw_networkx_edge_labels(
            self.graph, self.positions,
            edge_labels=edge_labels,
            font_color='#a8dadc', font_size=6, ax=ax
        )

        # Legend
        legend_items = [
            mpatches.Patch(color='#2ecc71', label='Gate/Entry'),
            mpatches.Patch(color='#95a5a6', label='Parking'),
            mpatches.Patch(color='#3498db', label='Admin Zone'),
            mpatches.Patch(color='#9b59b6', label='Main/B Building'),
            mpatches.Patch(color='#d68910', label='D Floor (CS Labs)'),
            mpatches.Patch(color='#e74c3c', label='E Floor (Adv Labs)'),
            mpatches.Patch(color='#00ff88', label='Start Node'),
            mpatches.Patch(color='#ff4444', label='Goal Node'),
            mpatches.Patch(color='#e94560', label='Selected Path'),
        ]
        ax.legend(handles=legend_items, loc='upper left',
                  facecolor='#1a1a2e', labelcolor='white', fontsize=8,
                  framealpha=0.9)

        title = "Abasyn University Peshawar — Real Campus Map (Civil Side)"
        if path:
            title += f"\n🔴 Route: {' → '.join(path)}"
        ax.set_title(title, color='white', fontsize=11, fontweight='bold', pad=12)
        ax.axis('off')
        plt.tight_layout()
        plt.show()
