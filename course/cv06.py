import numpy as np


def writeMatrixToCsv(adjacencyMat: np.ndarray, filename: str):
    with open(filename, "wt") as out:
        out.write("Source;Target\n")
        for i in range(len(adjacencyMat)):
            for j in range(i + 1, len(adjacencyMat)):
                if adjacencyMat[i][j]:
                    out.write(f"{i};{j}\n")


NODES = 550
PROBABILITIES = [0.001, 0.0059, 0.01]

if __name__ == '__main__':
    with open("data/nodes550.csv", "wt") as out:
        out.write("Id\n")
        for i in range(NODES):
            out.write(f"{i}\n")
    for probability in PROBABILITIES:
        adjacencyMatrix = np.zeros((NODES, NODES))
        for i in range(NODES):
            for j in range(i + 1, NODES):
                if np.random.rand() < probability:
                    adjacencyMatrix[i, j] = 1
                    adjacencyMatrix[j, i] = 1
        writeMatrixToCsv(adjacencyMatrix, f"data/graph_p{probability:.4f}.csv")
