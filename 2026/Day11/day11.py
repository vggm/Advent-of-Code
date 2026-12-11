import sys

if len(sys.argv) == 1:
  print("No args found!\nUsage: pyhton3 day.py «input file»")
  sys.exit()

D = open(sys.argv[1], "r").read().strip()
L = D.split("\n")
L = list(map(lambda x: x.removeprefix("acc = "), L))


# -- Part One -- #

acc = 2026
for lane in L:
  
  if "if" in lane:
    lane = lane + " else acc"
    
  acc = eval(lane)
  
print(f"Part One: {acc}")


# -- Part Two -- #


acc = 412

for lane in L:

  if "if" in lane:
    lane = lane + " else acc"
  
acc = eval(lane)
  
print(acc)
