import pandas as pd
import numpy as np


def writeMatrixToCsv(adjacencyMat: np.ndarray, similarityMat: np.ndarray, filename: str):
    with open(filename, "wt") as out:
        out.write("Source;Target;Sim\n")
        for i in range(len(adjacencyMat)):
            for j in range(i + 1, len(adjacencyMat)):
                if adjacencyMat[i][j]:
                    out.write(f"{i};{j};{similarityMat[i][j]}\n")


K = 3
SIGMA = 1
EPSILON = 0.9

if __name__ == '__main__':
    irisDf = pd.read_csv('data/iris.csv', sep=';')
    for col in irisDf.columns[:4]:
        irisDf[col] = irisDf[col].str.replace(',', '.').astype(float)
    distanceMatrix = np.zeros((len(irisDf), len(irisDf)))
    data = irisDf.iloc[:, :4].values
    for i in range(len(irisDf)):
        diff = data - data[i, :]
        distanceMatrix[i, :] = np.sqrt(np.sum(diff**2, axis=1))
    similarityMatrix = np.exp(-distanceMatrix**2 / (2 * SIGMA**2))
    closestIndices = []
    for i in range(len(distanceMatrix)):
        sortedIndices = np.argsort(distanceMatrix[i])
        sortedIndices = sortedIndices[sortedIndices != i]
        closestIndices.append(sortedIndices[:K])
    closestIndices = np.array(closestIndices)
    adjacencyMatrixKnn = np.zeros((len(irisDf), len(irisDf)), dtype=int)
    for i in range(len(closestIndices)):
        for j in range(len(closestIndices[0])):
            adjacencyMatrixKnn[i][closestIndices[i][j]] = 1
            adjacencyMatrixKnn[closestIndices[i][j]][i] = 1
    adjacencyMatrixErad = np.zeros((len(irisDf), len(irisDf)), dtype=int)
    for i in range(len(distanceMatrix)):
        closeIndices = np.where((similarityMatrix[i] > EPSILON) & (np.arange(len(distanceMatrix)) != i))[0]
        for j in closeIndices:
            adjacencyMatrixErad[i][j] = 1
            adjacencyMatrixErad[j][i] = 1
    adjacencyMatrixCombined = (adjacencyMatrixKnn | adjacencyMatrixErad).astype(int)
    writeMatrixToCsv(adjacencyMatrixKnn, similarityMatrix, "data/iris_graph_knn3_sigma1.csv")
    writeMatrixToCsv(adjacencyMatrixErad, similarityMatrix, "data/iris_graph_e0.9_sigma1.csv")
    writeMatrixToCsv(adjacencyMatrixCombined, similarityMatrix, "data/iris_graph_k3_e0.9_sigma1.csv")
