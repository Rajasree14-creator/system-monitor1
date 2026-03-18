import csv
import json

# -------- CONFIG --------
CALLS_FILE = "calls.csv"
CONTAINS_FILE = "contains.csv"
OUTPUT_FILE = "graph.json"

# optional filter (only your project)
PROJECT_KEYWORDS = ["src/", "app/", "include/"]

# -------- DATA STRUCTURES --------
nodes = {}
edges = []

def add_node(name, ntype):
    if name not in nodes:
        nodes[name] = {
            "id": name,
            "type": ntype
        }

def add_edge(src, dst, etype):
    edges.append({
        "source": src,
        "target": dst,
        "type": etype
    })

# -------- LOAD CONTAINS --------
with open(CONTAINS_FILE) as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) < 2:
            continue

        file, func = row[0], row[1]

        # filter only your project files
        if not any(k in file for k in PROJECT_KEYWORDS):
            continue

        add_node(file, "file")
        add_node(func, "function")

        add_edge(file, func, "CONTAINS")

# -------- LOAD CALLS --------
with open(CALLS_FILE) as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) < 2:
            continue

        caller, callee = row[0], row[1]

        # skip library noise (optional)
        if callee.startswith("f") or callee.startswith("std"):
            continue

        add_node(caller, "function")
        add_node(callee, "function")

        add_edge(caller, callee, "CALLS")

# -------- BUILD FINAL JSON --------
graph = {
    "nodes": list(nodes.values()),
    "edges": edges
}

with open(OUTPUT_FILE, "w") as f:
    json.dump(graph, f, indent=2)

print("Graph saved to graph.json")
print(f"Nodes: {len(nodes)}")
print(f"Edges: {len(edges)}")
