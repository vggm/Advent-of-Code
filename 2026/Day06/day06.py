
D = open("input.txt", "r").read().strip()
L = D.split("\n")

manual = list(map(lambda x: x.split("-"), L))

import networkx as nx 

graph = nx.DiGraph()

for A, connections in manual:
  for B in connections.split(","):
    graph.add_edge(A, B)


# -- Part One -- #

import matplotlib.pyplot as plt

subax1 = plt.subplot(121)
nx.draw(graph, with_labels=True, font_weight='bold')
plt.savefig("test.png")



# -- Part Two -- #
