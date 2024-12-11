import random
import numpy as np


def writeMatrixToCsv(adjacencyMat: np.ndarray, filename: str):
    with open(filename, "wt") as out:
        out.write("Source;Target\n")
        for i in range(len(adjacencyMat)):
            for j in range(i + 1, len(adjacencyMat)):
                if adjacencyMat[i][j]:
                    out.write(f"{i};{j}\n")


def preferentialAttachment(numNodes: int, edgesToAdd: int, startNodes: int):
    if edgesToAdd > startNodes or numNodes < startNodes:
        raise ValueError("Ensure edgesToAdd <= startNodes and numNodes >= startNodes.")
    adjacencyMatrix = np.zeros((numNodes, numNodes), dtype=int)
    pickList = np.zeros(2 * (startNodes - 1 + edgesToAdd * (numNodes - startNodes)), dtype=int)
    pickListSize = 0
    for i in range(startNodes - 1):
        adjacencyMatrix[i][i + 1] = 1
        adjacencyMatrix[i + 1][i] = 1
        pickList[pickListSize] = i
        pickList[pickListSize + 1] = i + 1
        pickListSize += 2
    for i in range(startNodes, numNodes):
        neighbours = set()
        for m in range(edgesToAdd):
            pick = pickList[random.randint(0, pickListSize - 1)]
            while pick in neighbours:
                pick = pickList[random.randint(0, pickListSize - 1)]
            neighbours.add(pick)
            adjacencyMatrix[i][pick] = 1
            adjacencyMatrix[pick][i] = 1
            pickList[pickListSize + m * 2] = i
            pickList[pickListSize + m * 2 + 1] = pick
        pickListSize += 2 * edgesToAdd
    return adjacencyMatrix


if __name__ == '__main__':
    writeMatrixToCsv(preferentialAttachment(550, 2, 5), "data/pa_n550_m2.csv")
    writeMatrixToCsv(preferentialAttachment(550, 3, 5), "data/pa_n550_m3.csv")
