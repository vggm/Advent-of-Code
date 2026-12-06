

file_name_opts = ["input.txt", "test.txt"]
file_name = file_name_opts[0]

D = open(file_name, "r").read().strip()
L = D.split("\n")

manual = list(map(lambda x: x.split("-"), L))

from collections import defaultdict

graph = defaultdict(set)
for A, connections in manual:
  for B in connections.split(","):
    graph[A].add(B)
    graph[B].add(A)


# -- Part One -- #

print("## --- Part One : Expand All Vertex --- ##")

from collections import deque
from math import sqrt

if file_name == "test.txt":
  for node, conn in graph.items():
    print(f"node {node}: {conn}")
    
total_nodes = len(graph)
N = int(sqrt(total_nodes))
max_steps = N - 1
vertexs_set = {node for node, conn in graph.items() if len(conn) == 2}
vertex_list = list(vertexs_set)
print("vertexs:", vertexs_set)
print(f"{total_nodes=}, {N=}, {max_steps=}")
print()

start_node = vertexs_set.pop()
print(f"{start_node=}")
seen = {start_node}
stack = deque([start_node])
while stack:
  node = stack.popleft()
  
  for curr_node in graph[node]:
    if len(graph[curr_node]) <= 3 and curr_node not in seen:
      
      if len(graph[curr_node]) == 2:
        vertexs_set.remove(curr_node)
        continue
      
      seen.add(curr_node)
      stack.append(curr_node)


opposite_node = vertexs_set.pop()
print(f"{opposite_node=}")


def expand_node(start: str) -> set:
  seen = {start}
  possible_solution = set()
  
  stack = deque([(start, 0)])
  while stack:
    node, step = stack.popleft()
    
    if step == max_steps:
      possible_solution.add(node)
      continue
    
    for nxt_node in graph[node]:
      if len(graph[nxt_node]) >= 3 and nxt_node not in seen:
        seen.add(nxt_node)
        stack.append((nxt_node, step+1))

  return possible_solution
  

P = [expand_node(v) for v in vertex_list]

from functools import reduce

print(f"\nSolution: {(reduce(lambda a,b: a&b, P)).pop()}")


print("\n## --- Part One : Edu Solution --- ##")

vertexs_set = set(vertex_list)

curr_node = next(iter(vertexs_set))
seen = set()

for _ in range((N-1)//2):
  seen.add(curr_node)
  
  nxt_nodes = []
  for nxt in graph[curr_node]:
    if nxt not in seen:
      nxt_nodes.append(nxt)
      seen.add(nxt)
  
  A, B = nxt_nodes
  common_node = ((graph[A] & graph[B]) - seen).pop()
  curr_node = common_node

print(f"Solution: {curr_node}")
  

# -- Part Two -- #

print("\n## --- Part Two --- ##")

name2coord = {}
coord2name = {}

prv_node = next(iter(vertexs_set))
cur_node = next(iter(graph[prv_node]))

name2coord[prv_node] = (0, 0) 
coord2name[(0, 0)] = prv_node

for j in range(1, N):
  
  name2coord[cur_node] = (0, j)
  coord2name[(0, j)] = cur_node
  
  tmp = cur_node
  cur_node = {node 
                for node in graph[cur_node] 
                  if len(graph[node]) <= 3 
                  and node not in name2coord}.pop()
  prv_node = tmp

for i in range(1, N): 
  for j in range(N):
    cur_node = (graph[coord2name[(i-1, j)]] - name2coord.keys()).pop()
    name2coord[cur_node] = (i, j)
    coord2name[(i, j)] = cur_node
    
    
O1 = (47, 30)
O2 = (29, 59)
O3 = (56, 35)
print(f"{O1=}, {O2=}, {O3=}")

P1 = name2coord["1"]
P2 = name2coord["2"]
P3 = name2coord["3"]
P2026 = name2coord["2026"]
print(f"{P1=}, {P2=}, {P3=}, {P2026=}")

p12 = (P1[0] - P2[0], P1[1] - P2[1])
o12 = (O1[0] - O2[0], O1[1] - O2[1])
p13 = (P1[0] - P3[0], P1[1] - P3[1])
o13 = (O1[0] - O3[0], O1[1] - O3[1])
p23 = (P2[0] - P3[0], P2[1] - P3[1])
o23 = (O2[0] - O3[0], O2[1] - O3[1])
p12026 = (P1[0] - P2026[0], P1[1] - P2026[1])

print(f"\n{o12=}, {p12=}")
print(f"{o13=}, {p13=}")
print(f"{o23=}, {p23=}")
print(f"{p12026=}")

det = p12[0] * p13[1] - p13[0] * p12[1]
a = (p12026[0] * p13[1] - p13[0] * p12026[1]) / det
b = (p12[0] * p12026[1] - p12026[0] * p12[1]) / det

o12026 = (a * o12[0] + b * o13[0], a * o12[1] + b * o13[1])
O2026 = (int(O1[0] - o12026[0]), int(O1[1] - o12026[1]))

print(f"\nSolution: {O2026[0]},{O2026[1]}")
