import numpy as np
from cv07 import preferentialAttachment, writeMatrixToCsv


def writeSampleToCsv(sampleNodes: np.ndarray, adjacencyMat: np.ndarray, filename: str):
    rebaseMapping = np.where(sampleNodes == 1)[0]
    rebasedAdjacencyMat = np.zeros((len(rebaseMapping), len(rebaseMapping)), dtype=int)
    print(f"'{filename}' real sample size: {len(rebasedAdjacencyMat)}")
    for i in range(len(rebasedAdjacencyMat)):
        for j in range(i + 1, len(rebasedAdjacencyMat)):
            rebasedAdjacencyMat[i][j] = adjacencyMat[rebaseMapping[i]][rebaseMapping[j]]
    writeMatrixToCsv(rebasedAdjacencyMat, filename)


def randomNodeSampling(adjacencyMat: np.ndarray, sampleSize: int):
    sample = np.zeros(len(adjacencyMat), dtype=int)
    sample[np.random.choice(len(adjacencyMat), sampleSize, replace=False)] = 1
    sampledAdjacencyMat = np.zeros((len(adjacencyMat), len(adjacencyMat)), dtype=int)
    for i in range(len(adjacencyMat)):
        for j in range(i + 1, len(adjacencyMat)):
            retainEdge = int(sample[i] and sample[j] and adjacencyMat[i][j])
            sampledAdjacencyMat[i][j] = retainEdge
            sampledAdjacencyMat[j][i] = retainEdge
    return sample, sampledAdjacencyMat


def randomWalkSampling(adjacencyMat: np.ndarray, sampleSize: int):
    sample = np.zeros(len(adjacencyMat), dtype=int)
    sampledAdjacencyMat = np.zeros((len(adjacencyMat), len(adjacencyMat)), dtype=int)
    currentNode = np.random.randint(len(sample))
    sample[currentNode] = 1
    currentSampleSize = 1
    while currentSampleSize < sampleSize:
        availableNeighbours = np.where(adjacencyMat[currentNode] == 1)[0]
        chosenNeighbour = availableNeighbours[np.random.randint(len(availableNeighbours))]
        if sample[chosenNeighbour] == 0:
            currentSampleSize += 1
            sample[chosenNeighbour] = 1
        sampledAdjacencyMat[currentNode][chosenNeighbour] = 1
        sampledAdjacencyMat[chosenNeighbour][currentNode] = 1
        currentNode = chosenNeighbour
    return sample, sampledAdjacencyMat


def snowballSampling(adjacencyMat: np.ndarray, sampleSize: int, selectSize: int):
    sample = np.zeros(len(adjacencyMat), dtype=int)
    sampledAdjacencyMat = np.zeros((len(adjacencyMat), len(adjacencyMat)), dtype=int)
    nextNodes = [np.random.randint(len(sample))]
    sample[nextNodes[0]] = 1
    currentSampleSize = 1
    while len(nextNodes) > 0 and currentSampleSize < sampleSize:
        currentNode = nextNodes.pop(0)
        availableNext = np.where((adjacencyMat[currentNode] == 1) & (sample == 0))[0]
        currentNext = np.random.choice(availableNext, size=min(selectSize, len(availableNext)), replace=False)
        sample[currentNext] = 1
        nextNodes.extend(list(currentNext))
        sampledAdjacencyMat[currentNode, currentNext] = 1
        sampledAdjacencyMat[currentNext, currentNode] = 1
        currentSampleSize += len(currentNext)
    return sample, sampledAdjacencyMat


if __name__ == '__main__':
    graph = preferentialAttachment(5000, 2, 5)
    writeMatrixToCsv(graph, "data/pa_n5000_m2.csv")
    writeSampleToCsv(*randomNodeSampling(graph, 750), "data/sample750_rn.csv")
    writeSampleToCsv(*randomWalkSampling(graph, 750), "data/sample750_rw.csv")
    writeSampleToCsv(*snowballSampling(graph, 750, 15), "data/sample750_sb15.csv")
