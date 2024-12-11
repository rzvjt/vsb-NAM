# Network Analysis Methods

![Python Version](https://img.shields.io/badge/python-3.11-blue)

## Introduction

Lab exercises and a semester project for a network analysis course. The labs build up from basic graph statistics on the Karate Club network to random and scale-free graph models, network sampling, degree distribution fitting and robustness. The project applies all of it to a real email network. Generated graphs are exported to CSV and visualized in Gephi.

## List of exercises

### Degree distribution
The Karate Club graph is loaded into an adjacency matrix and list, and its min, max and average vertex degree and its degree distribution are plotted.
[Script](course/cv01.py)

### Distances and closeness centrality
Floyd–Warshall computes all shortest paths, which give eccentricity, the diameter, mean distance and closeness centrality.
[Script](course/cv02.py)

### Clustering coefficient
The local and global clustering coefficients, and the clustering effect (average clustering coefficient for each vertex degree).
[Script](course/cv03.py)

### Community detection
Louvain, label propagation, Kernighan–Lin bisection, Girvan–Newman and k-clique communities are run on the Karate Club graph and compared by modularity.
[Script](course/cv04.py)

### Graph construction from vector data
The Iris dataset is turned into a graph using k-nearest neighbours, ε-radius (Gaussian similarity) and a combination of the two.
[Script](course/cv05.py)

### Random graphs (Erdős–Rényi)
Graphs with 550 nodes are generated at different edge probabilities, then their components, path lengths, degrees, clustering, communities and centralities are analysed.
[Script](course/cv06.py) · [Notebook](course/cv06.ipynb)

### Preferential attachment (Barabási–Albert)
A custom preferential attachment generator for m = 2 and m = 3, analysed with the same set of properties.
[Script](course/cv07.py) · [Notebook](course/cv07.ipynb)

### Network sampling
Random node, random walk and snowball sampling are applied to a 5000-node scale-free graph. Each sample's degree distribution is compared with the original's (Kolmogorov–Smirnov D).
[Script](course/cv08.py) · [Notebook](course/cv08.ipynb)

### Distribution fitting
Normal, exponential, power-law, Poisson and log-normal distributions are fitted to sampled data and to the degree distributions of random and preferential attachment networks, with CDF/CCDF plots and KS tests.
[Notebook](course/cv09.ipynb)

### Network robustness
Nodes of a Barabási–Albert network are removed one by one, either the highest-degree node (targeted attack) or a random one (failure). The plots track the component count, giant component size and average path length.
[Notebook](course/cv10.ipynb)

## Project

Analysis of the [ia-email-EU](https://networkrepository.com/ia-email-EU.php) network: degree distribution, centralities, clustering effect, connected components, and Leiden vs. Louvain community detection. The notebook and the report are in Czech.
[Notebook](project/project.ipynb) · [Report](project/project.pdf)

## Data and visualizations

Input and generated graphs (edge lists, mostly `;`-separated CSV) are in `data/`. Gephi renders of the random, preferential attachment, Iris and project graphs are in `gephi/`.

## Running it

```bash
pip install -r requirements.txt
```

All paths are relative to the repository root (`data/...`), so run scripts and notebooks from there, e.g. `python course/cv02.py`. In VS Code, set `jupyter.notebookFileRoot` to `${workspaceFolder}`.
