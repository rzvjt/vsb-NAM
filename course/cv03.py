import math, seaborn, matplotlib.pyplot as plt
from cv01 import loadCsvGraph
import numpy as np



def getVertexCC(adjacencyList: list[list], idx: int):
    subgraph, total = set(adjacencyList[idx]), 0
    if len(subgraph) <= 1:
        return 0
    for subIdx in subgraph:
        for subSubIdx in adjacencyList[subIdx]:
            total += int(subSubIdx in subgraph)
    return total / (len(subgraph) * (len(subgraph) - 1))



if __name__ == '__main__':
    GRAPH_VERTEX_COUNT = 34
    adjacencyMatrix, adjacencyList = loadCsvGraph("data/KarateClub.csv", GRAPH_VERTEX_COUNT)
    localCC = [getVertexCC(adjacencyList, idx) for idx in range(GRAPH_VERTEX_COUNT)]    
    print("Local clustering coefficient:")
    for idx, value in enumerate(localCC):
        print(f" {idx + 1}: {value:.3f}", end="\n" if idx % 5 == 4 or idx == len(localCC) - 1 else ", ")
    globalCC = sum(localCC) / GRAPH_VERTEX_COUNT
    print(f"Global clustering coefficient: {globalCC:.3f}")
    vertexesByDegree = [list() for _ in range(max(map(len, adjacencyList)) + 2)]
    for idx, vertex in enumerate(adjacencyList):
        vertexesByDegree[len(vertex)].append(idx)
    getClusteringEffect = lambda vs: sum(map(lambda v: localCC[v], vs)) / len(vs) if len(vs) > 0 else -math.inf
    localClusteringEffect = [getClusteringEffect(vertexes) for vertexes in vertexesByDegree]
    x = np.array(range(len(localClusteringEffect)))
    y = np.array(localClusteringEffect)
    mask = y != -math.inf
    plt.figure(figsize=(6, 5))
    seaborn.scatterplot(x=x[mask], y=y[mask])    
    plt.title("Clustering effect")
    plt.xlabel("Vertex degree")
    plt.ylabel("Clustering coefficient")
    plt.show()
    originalData = [line for line in open("data/LocalValues.csv", "rt")]
    with open("data/LocalValues.csv", "wt") as localValuesFile:
        for idx, value in enumerate(localCC):
            localValuesFile.write(f"{originalData[idx].strip()},{value}\n")
