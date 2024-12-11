import copy
from cv01 import loadCsvGraph



def floydWarshall(adjacencyMatrix: list[list]):
    distanceMatrix = copy.deepcopy(adjacencyMatrix)
    for k in range(len(distanceMatrix)):
        for y in range(len(distanceMatrix)):
            for x in range(len(distanceMatrix)):
                distanceMatrix[y][x] = min(distanceMatrix[y][x], distanceMatrix[y][k] + distanceMatrix[k][x])
    return distanceMatrix



if __name__ == '__main__':
    GRAPH_VERTEX_COUNT = 34
    adjacencyMatrix, adjacencyList = loadCsvGraph("data/KarateClub.csv", GRAPH_VERTEX_COUNT)
    distanceMatrix = floydWarshall(adjacencyMatrix)
    localEccentricity = [max(row) for row in distanceMatrix]
    print("Local eccentricity:")
    for idx, value in enumerate(localEccentricity):
        print(f" {idx + 1}: {value}", end="\n" if idx % 5 == 4 or idx == len(localEccentricity) - 1 else ", ")
    globalDiameter = max(localEccentricity)
    print(f"Global diameter: {globalDiameter}")
    localMeanDistance = [sum(row) / (len(row) - 1) for row in distanceMatrix]
    print("Local mean distance:")
    for idx, value in enumerate(localMeanDistance):
        print(f" {idx + 1}: {value:.3f}", end="\n" if idx % 5 == 4 or idx == len(localMeanDistance) - 1 else ", ")
    globalMeanDistance = sum(localMeanDistance) / len(localMeanDistance)
    print(f"Global mean distance: {globalMeanDistance:.3f}")
    closenessCentrality = [len(row) / sum(row) for row in distanceMatrix]
    print("Closeness centrality:")
    with open("data/LocalValues.csv", "wt") as localValuesFile:
        for idx, value in enumerate(closenessCentrality):
            print(f" {idx + 1}: {value:.3f}", end="\n" if idx % 5 == 4 or idx == len(closenessCentrality) - 1 else ", ")
            localValuesFile.write(f"{idx + 1},{len(adjacencyList[idx])},{value}\n")
