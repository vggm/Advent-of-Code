
D = open("input.txt", "r").read().strip()

OPTS = list(map(lambda x: x[1:-1], D.split(" ")))


from utils import *

math_func = {}
for opt in OPTS:
  if opt.startswith("*"):
    math_func[opt] = multi(int(opt.removeprefix("*")))
  
  elif opt.startswith("/"):
    math_func[opt] = div(int(opt.removeprefix("/")))
  
  elif opt == "oct":
    math_func[opt] = oct_op()
  
  elif opt == "bksp":
    math_func[opt] = bksp_op()
  
  else:
    if len(opt) > 1:
      a, b = opt.split("->")
      math_func[opt] = change(a, b)
    
    else:
      math_func[opt] = append(int(opt))


# -- Part One -- #

ans = 0
results = set()

def bt(step=0, total=0):
  global ans
  if step == 3:
    if total not in results:
      results.add(total)
      ans += total
    return
  
  for opt, func in math_func.items():
    bt(step+1, func(total))
    
    
bt()
print(f"Part One: {ans}")


# -- Part Two Recursive -- #

def num_len(n: int) -> int:
  if n < 10:
    return 1
  
  return num_len(n//10) + 1


import sys
sys.setrecursionlimit(99999)


ans = 0
seen = set()
def bt(total=0):
  global seen, ans
  
  if total in seen:
    return
  
  seen.add(total)
  ans += total

  for opt, func in math_func.items():
    
    parcial = func(total)
    if num_len(parcial) <= 4:
      bt(parcial)
    
    
bt()
print(f"Part Two Recursive: {ans}")


# -- Part Two Iter -- #

def num_len(n: int) -> int:
  if n < 10:
    return 1
  
  return num_len(n//10) + 1


from collections import deque


ans = 0
seen = set()
stack = deque([0])

while stack:
  
  total = stack.popleft()
  ans += total
  
  for opt, func in math_func.items():
      
      parcial = func(total)
      if num_len(parcial) <= 4 and parcial not in seen:
        stack.append(parcial)
        seen.add(parcial) 
    
    
print(f"Part Two Iterative: {ans}")
