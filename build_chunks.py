import json

with open("graph.json") as f:
    graph = json.load(f)

chunks = []

for e in graph["edges"]:
    if e["type"] == "CALLS":
        text = f"{e['source']} calls {e['target']}"
    elif e["type"] == "CONTAINS":
        text = f"{e['source']} contains {e['target']}"
    else:
        continue

    chunks.append(text)

with open("chunks.txt", "w") as f:
    for c in chunks:
        f.write(c + "\n")

print("chunks.txt created!")
