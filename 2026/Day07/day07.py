
D = open("input.txt", "r").read().strip()
L = D.split("\n")

from collections import defaultdict

value = {}
dependencies = defaultdict(set)
tree = defaultdict(list)

for lane in L:
  node, rest = lane.split(" is ")
  
  if rest.startswith("at"):
    value[node] = tuple(map(int, rest.removeprefix("at ").split(",")))
    continue
  
  if rest.startswith("between"):
    nodes_dependency = rest.removeprefix("between ").split(" and ")
    tree[node].append(["between", nodes_dependency])
    
    for n in nodes_dependency:
      dependencies[n].add(node)
      
    continue
  
  # else is from
  op, depend_on = rest.split(" from ")
  tree[node].append(["from", [depend_on, tuple(map(int, op.split(",")))]])
  
  dependencies[depend_on].add(node)
  
  
# -- Part One -- #

def explore_node(node: str) -> tuple[int, int] | None:

  if value.get(node) is not None:
    return value[node]
  
  for child in tree[node]:
    if child[0] == "between":
      P1, P2 = child[1]
      V1, V2 = explore_node(P1), explore_node(P2)
      
      if V1 is None or V2 is None:
        continue
      
      value[node] = (V1[0] + V2[0])//2, (V1[1] + V2[1])//2
      return value[node]
    
    if child[0] == "from":
      depend_on, op = child[1]
      
      x, y = op
      son_value = explore_node(depend_on)
      
      if son_value is None:
        continue
      
      value[node] = son_value[0] + x, son_value[1] + y
      return value[node]

  return None


ans = explore_node("SHOVEL")
print(f"Part One: {ans[0]},{ans[1]}")


# -- Part Two -- #

ans = explore_node("GPQPTJ")
if ans is not None:
  print(f"Part Two: {ans[0]},{ans[1]}")
else:
  print(f"No result found!")

