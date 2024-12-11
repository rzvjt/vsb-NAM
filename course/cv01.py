import math, seaborn, matplotlib.pyplot as plt



def loadCsvGraph(filename: str, vertexCount: int):
    initValue = lambda y, x: 0 if y == x else math.inf
    adjacencyMatrix = [[initValue(y, x) for x in range(vertexCount)] for y in range(vertexCount)]
    adjacencyList = [[] for _ in range(vertexCount)]
    with open(filename, "rt") as file:
        for line in file:
            y, x = map(int, line.strip().split(";", 1))
            adjacencyMatrix[y - 1][x - 1] = 1
            adjacencyMatrix[x - 1][y - 1] = 1
            adjacencyList[y - 1].append(x - 1)
            adjacencyList[x - 1].append(y - 1)
    return adjacencyMatrix, adjacencyList



if __name__ == '__main__':
    GRAPH_VERTEX_COUNT = 34
    adjacencyMatrix, adjacencyList = loadCsvGraph("data/KarateClub.csv", GRAPH_VERTEX_COUNT)
    minVertexDegree = min(map(len, adjacencyList))
    maxVertexDegree = max(map(len, adjacencyList))
    averageVertexDegree = sum(map(len, adjacencyList)) / GRAPH_VERTEX_COUNT
    print(f"Vertex degrees - min: {minVertexDegree}, max: {maxVertexDegree}, average: {averageVertexDegree:.02f}")
    vertexDegreeFrequency = [0] * (maxVertexDegree + 2)
    for degreeCount in map(len, adjacencyList):
        vertexDegreeFrequency[degreeCount] += 1
    relativeVertexDegreeFrequency = list(map(lambda x: x / sum(vertexDegreeFrequency), vertexDegreeFrequency))
    seaborn.barplot(vertexDegreeFrequency)
    plt.axvline(averageVertexDegree, color='red', linestyle='--')
    plt.ylabel('# of nodes')
    plt.xlabel('degrees (# of connections)')
    plt.title('Karate Club Degree Distribution')
    plt.show()
    seaborn.barplot(list(map(lambda x: 100*x, relativeVertexDegreeFrequency)))
    plt.axvline(averageVertexDegree, color='red', linestyle='--')
    plt.ylabel(f'% of nodes')
    plt.xlabel(f'degrees (# of connections)')
    plt.title('Karate Club Degree Distribution')
    plt.show()
