

input_file_options = ["input.txt", "test1.txt", "test2.txt", "test3.txt"]
input_file = input_file_options[0]

D = open(input_file, "r").read().strip()
L = D.split("\n")

M = list(map(lambda row: list(map(lambda x: int(x == "#"), row)), L))


ROWS, COLS = len(M), len(M[0])


def print_matrix():
  for row in M:
    for x in row:
      print("#" if x else " ", end=" ")
    print()
  print()


if input_file != "input.txt":
  print_matrix()


# -- Part One -- #

ans = 0
for i in range(ROWS):
  for j in range(COLS):
    if not M[i][j]:
      continue
    
    for k in range(j+1, COLS):
      if not M[i][k]:
        continue
        
      if i+(k-j) < ROWS and M[i+(k-j)][j] and M[i+(k-j)][k]:
        ans += 1


print(f"Part One: {ans}")


# -- Part Two -- #
