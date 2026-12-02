
D = open("input.txt", "r").read().strip()
L = D.split("\n")

P = open("few_waypoints.txt", "r").read().strip()
N = len(P)


# -- Part One -- #

def next_pointer(curr: int) -> int:
  return (curr + 1) % N 


def run_program(program: str) -> int:
  # print(program)
  # print(P)
  ans = 0
  prev = ""
  pointer = 0
  
  for color in program:
    steps = 0
    
    if color == prev:
      pointer = next_pointer(pointer)
      steps += 1
    
    while P[pointer] != color:
      pointer = next_pointer(pointer)
      steps += 1

    prev = color
    ans += steps
    
  return ans


print("Part One:")
for program in L:
  print(
    "\t- {}: {}".format(
      program 
        if len(program) <= 8 
        else program[:5] + "...", 
      run_program(program)))


# -- Part Two -- #

def next_pointer(curr: int) -> int:
  return (curr + 1) % N 


def run_program(program: str) -> int:

  ans = 0
    
  return ans


print("Part Two:")
for program in L:
  print(
    "\t- {}: {}".format(
      program 
        if len(program) <= 8 
        else program[:5] + "...", 
      run_program(program)))
