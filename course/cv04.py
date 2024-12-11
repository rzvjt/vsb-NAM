import networkx as nx
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import itertools as it



def getCommunityMap(communities):
    node_community_map = {}
    for idx, community in enumerate(communities):
        for node in community:
            if node not in node_community_map:
                node_community_map[node] = []
            node_community_map[node].append(idx)
    return node_community_map


def visualizeCommunities(graph, communities, name: str, modularity: float):
    node_community_map = getCommunityMap(communities)
    palette = sns.color_palette('hsv', len(communities))
    default_color = 'gray'
    node_colors = []
    pos = nx.spring_layout(graph)
    plt.figure(figsize=(9, 9))
    ax = plt.gca()
    ax.set_aspect('equal')
    for node in graph.nodes():
        if node in node_community_map:
            if len(node_community_map[node]) > 1:
                x, y = pos[node]
                num_communities = len(node_community_map[node])
                for i, community in enumerate(node_community_map[node]):
                    start_angle = (360 / num_communities) * i
                    end_angle = (360 / num_communities) * (i + 1)
                    wedge = patches.Wedge((x, y), 0.05, start_angle, end_angle, facecolor=palette[community], edgecolor='w')
                    ax.add_patch(wedge)
                node_colors.append(None)
            else:
                node_colors.append(palette[node_community_map[node][0]])
        else:
            node_colors.append(default_color)
    node_colors = [color for color in node_colors if color is not None]
    nodes_to_draw = [node for node in graph.nodes() if len(node_community_map.get(node, [])) <= 1]
    nx.draw_networkx_edges(graph, pos, alpha=0.5)
    nx.draw_networkx_labels(graph, pos, font_size=12, font_color="black")
    nx.draw_networkx_nodes(graph, pos, nodelist=nodes_to_draw, node_color=node_colors, node_size=500)
    if modularity is None:
        plt.title(f"Network Community Graph {name}", size=15)
    else:
        plt.title(f"Network Community Graph {name}, modularity: {modularity:.3f}", size=15)
    plt.axis("off")
    plt.show()
 


if __name__ == '__main__':
    karate = nx.karate_club_graph()
    karate_lc = nx.algorithms.community.louvain_communities(karate)
    karate_lc_mod = nx.algorithms.community.modularity(karate, karate_lc)
    visualizeCommunities(karate, karate_lc, "louvain_communities", karate_lc_mod)
    karate_lpc = nx.algorithms.community.label_propagation_communities(karate)
    karate_lpc_mod = nx.algorithms.community.modularity(karate, karate_lpc)
    visualizeCommunities(karate, karate_lpc, "label_propagation_communities", karate_lpc_mod)
    karate_klb = nx.algorithms.community.kernighan_lin_bisection(karate)
    karate_klb1 = nx.algorithms.community.kernighan_lin_bisection(karate.subgraph(list(karate_klb[0])))
    karate_klb2 = nx.algorithms.community.kernighan_lin_bisection(karate.subgraph(list(karate_klb[1])))
    karate_klb = karate_klb1 + karate_klb2
    karate_klb_mod = nx.algorithms.community.modularity(karate, karate_klb)
    visualizeCommunities(karate, karate_klb, "kernighan_lin_bisection", karate_klb_mod)
    karate_gn = next(it.islice(nx.algorithms.community.girvan_newman(karate), 2, None))
    karate_gn_mod = nx.algorithms.community.modularity(karate, karate_gn)
    visualizeCommunities(karate, karate_gn, "girvan_newman", karate_gn_mod)
    karate_kcc = list(nx.algorithms.community.k_clique_communities(karate, 3))
    visualizeCommunities(karate, karate_kcc, "k_clique_communities_k=3", None)
    community_maps = [
        getCommunityMap(karate_lc), 
        getCommunityMap(karate_lpc), 
        getCommunityMap(karate_klb), 
        getCommunityMap(karate_gn), 
        getCommunityMap(karate_kcc)
    ]
    originalData = [line for line in open("data/LocalValues.csv", "rt")]
    with open("data/LocalValues2.csv", "wt") as localValuesFile:
        for idx in range(len(karate.nodes())):
            localValuesFile.write(f"{originalData[idx].strip()},")
            for num, map in enumerate(community_maps):
                value = map.get(idx, [])
                if len(value) == 1:
                    value = value[0]
                localValuesFile.write(f"{value}{',' if num < 4 else ''}")
            localValuesFile.write("\n")
