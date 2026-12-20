# 🎓 Smart Campus Navigation and Decision-Making Agent
### Abasyn University, Peshawar — AI Project

---

## 📌 Project Overview

This project implements an **Intelligent Navigation Agent** for Abasyn University Peshawar campus. The agent uses the **A\* Search Algorithm** to find the **shortest and most optimal path** between any two campus locations, while intelligently handling **blocked or inaccessible routes**.

The system models the campus as a **weighted graph** where:
- **Nodes** = Campus locations (Gate, CS Department, Library, etc.)
- **Edges** = Paths between locations with travel costs
- **Blocked edges** = Inaccessible paths (under construction, closed, etc.)

---

## 🚀 How to Run

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python main.py
```

### Step 3: Use the GUI
1. Select **Start Location** from the dropdown
2. Select **Destination** from the dropdown
3. Click **"Find Path"** → Agent finds shortest route using A*
4. Click **"Show Graph"** → View full campus map
5. Click **"Blocked Paths"** → See current obstacles

---

## 🏗️ Project Structure

```
smart_campus_navigation/
│
├── data/
│   ├── campus_map.json       # Campus nodes, coordinates, edges
│   └── blocked_paths.json    # Currently blocked paths
│
├── algorithms/
│   └── astar.py              # A* Search Algorithm implementation
│
├── core/
│   ├── graph_builder.py      # Loads JSON data → NetworkX graph
│   └── agent.py              # SmartCampusAgent (AI decision-maker)
│
├── ui/
│   ├── gui.py                # Tkinter + Matplotlib GUI
│   └── university_logo.png   # Custom university-style window icon
│
├── main.py                   # Application entry point
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🗺️ Graph-Based Map | Campus represented as a weighted undirected graph |
| 🤖 A\* Algorithm | Finds shortest path using heuristic search |
| 🚧 Obstacle Handling | Blocked paths automatically removed from graph |
| 🧠 Intelligent Agent | Goal-based agent with dynamic decision-making |
| 🖥️ GUI Interface | User-friendly Tkinter GUI with dropdowns and buttons |
| 📊 Visualization | Matplotlib graph with highlighted path display |
| ⚠️ Blocked Path Info | View all currently blocked routes |

---

## 🏫 Campus Locations

| Location | Coordinates |
|----------|-------------|
| Gate | (1, 5) |
| Admin Block | (3, 7) |
| CS Department | (5, 6) |
| Library | (5, 3) |
| Cafeteria | (3, 2) |
| Auditorium | (7, 5) |
| Parking | (1, 2) |

---

## 🧠 Algorithm Explanation — A\*

A\* (A-Star) is an **informed search algorithm** that finds the shortest path using:

```
f(n) = g(n) + h(n)
```

- **g(n)** = Actual cost from start to current node
- **h(n)** = Heuristic (estimated cost from current to goal)
- **f(n)** = Total estimated cost

We use **Euclidean distance** as the heuristic — it never overestimates, making A\* **admissible** and **optimal**.

---

## 👨‍💻 Technologies Used

- **Python 3.x** — Core programming language
- **NetworkX** — Graph creation and manipulation
- **Matplotlib** — Graph visualization
- **Tkinter** — GUI framework (built into Python)

---

## 📝 Sample Output

```
[MAIN] Loading campus map...
[INFO] Blocked path removed: Gate ↔ Admin Block (Construction Work)
[MAIN] Graph loaded: 7 nodes, 11 edges
[AGENT] Navigation request: Gate → Library
[AGENT] Running A* search...
[AGENT] Path found: Gate → CS Department → Library | Cost: 8
```

---

*Project by: [Your Name] | Abasyn University Peshawar | AI Course*
