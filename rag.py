import json
from sentence_transformers import SentenceTransformer
import faiss

# -------------------------------
# Load graph
# -------------------------------
with open("graph.json") as f:
    graph = json.load(f)

# -------------------------------
# Load chunks
# -------------------------------
with open("chunks.txt") as f:
    texts = [line.strip() for line in f.readlines()]

print("Loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Creating embeddings...")
embeddings = model.encode(texts)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

# -------------------------------
# SEARCH
# -------------------------------
def search(query, k=5):
    q_emb = model.encode([query])
    D, I = index.search(q_emb, k)
    return [texts[i] for i in I[0]]

# -------------------------------
# IMPACT ANALYSIS
# -------------------------------
def find_impact(function_name):
    visited = set()
    stack = [function_name]
    impacted = set()

    while stack:
        func = stack.pop()

        for e in graph["edges"]:
            if e["type"] == "CALLS" and e["target"] == func:
                caller = e["source"]

                if caller not in visited:
                    visited.add(caller)
                    impacted.add(caller)
                    stack.append(caller)

    return list(impacted)
# -------------------------------
# FLOW (forward calls)
# -------------------------------
def find_flow(function_name):
    flow = []

    for e in graph["edges"]:
        if e["type"] == "CALLS" and e["source"] == function_name:
            flow.append(e["target"])

    return flow

# -------------------------------
# EXPLAIN FUNCTION
# -------------------------------
def explain_function(function_name):
    print(f"\n Function: {function_name}")

    # find file
    for e in graph["edges"]:
        if e["type"] == "CONTAINS" and e["target"] == function_name:
            print(f" Defined in: {e['source']}")

    # what it calls
    calls = find_flow(function_name)
    if calls:
        print("Calls:")
        for c in calls:
            print("  -", c)

    # who calls it
    callers = find_impact(function_name)
    if callers:
        print("Called by:")
        for c in callers:
            print("  -", c)

# -------------------------------
# MAIN LOOP
# -------------------------------
print("\n Code Assistant Ready!\n")

while True:
    query = input("Ask: ")

    # ---------------- IMPACT ----------------
    if query.startswith("impact"):
        func = query.split()[-1]
        impacted = find_impact(func)

        print(f"\n If you change '{func}', affected functions:")
        for f in impacted:
            print("-", f)

        continue

    # ---------------- FLOW ----------------
    if query.startswith("flow"):
        func = query.split()[-1]
        flow = find_flow(func)

        print(f"\n Flow from '{func}':")
        for f in flow:
            print("-", f)

        continue

    # ---------------- EXPLAIN ----------------
    if query.startswith("explain"):
        func = query.split()[-1]
        explain_function(func)
        continue

    # ---------------- RAG SEARCH ----------------
    results = search(query)

    print("\n Relevant info:")
    for r in results:
        print("-", r)
