
D = open("test.txt", "r").read().strip()
L = D.split("\n")

P = open("few_waypoints.txt", "r").read().strip()
N = len(P)


# -- Part One -- #

def run_program(program: str) -> int:
  
  ans = 0
  for color in program:
    pass
  
  return ans


print("Part One:")
for program in L:
  print(
    "\t- {}: {}".format(
      program 
        if len(program) <= 8 
        else program[:5] + "...", 
      run_program(program)))
