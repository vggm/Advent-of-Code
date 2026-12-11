
D = open("test2.txt", "r").read().strip()
L = D.split("\n")

maze = list(map(list, L))

N, M = len(maze), len(maze[0])
print(f"{N=}, {M=}")


def show_matrix():
  for row in maze:
    print(*row)
  print()

show_matrix()

VOID = "."

value = {
  "|": 2,
  "-": 3,
  "F": 5,
  "7": 7,
  "L": 11,
  "J": 13
}


# -- Part One -- #

def check_pos(i: int, j: int):
  
  if (i-1 >= 0 and maze[i-1][j] in ["F", "7", "|"] and i+1 < N and maze[i+1][j] in ["L", "J", "|",]):
    return "|"
  
  if (j-1 >= 0 and maze[i][j-1] in ["F", "L", "-"] and j+1 < M and maze[i][j+1] in ["-", "L", "F"]):
    return "-"
  
  if (j+1 < M and maze[i][j+1] in ["J", "7", "-", "."]) \
    and (i+1 < N and maze[i+1][j] in ["J", "L", "|", "."]) \
    and (j-1 < 0 or maze[i][j-1] not in ["F", "-", "L", "."]) \
    and (i-1 < 0 or maze[i-1][j] not in ["F", "|", "7", "."]):
    return "F"
  
  if (j+1 < M and maze[i][j+1] in ["J", "7", "-", "."]) \
    and (i-1 >= 0 and maze[i-1][j] in ["F", "7", "|", "."]) \
    and (j-1 < 0 or maze[i][j-1] not in [".", "L", "-", "F"]) \
    and (i+1 == N or maze[i+1][j] not in ["L", "|", "J", "."]):
    return "L"
  
  if (j-1 >= 0 and maze[i][j-1] in ["F", "L", "-", "."]) \
    and (i-1 >= 0 and maze[i-1][j] in ["F", "7", "|", "."]) \
    and (j+1 == M or maze[i][j+1] not in [".", "7", "-", "J"]) \
    and (i+1 == N or maze[i+1][j] not in ["L", "|", "J", "."]):
    return "J"
  
  if (j-1 >= 0 and maze[i][j-1] in ["F", "L", "-", "."]) \
    and (i+1 < N and maze[i+1][j] in ["J", "L", "|", "."]) \
    and (j+1 == M or maze[i][j+1] not in [".", "J", "-", "7"]) \
    and (i-1 < 0 or maze[i-1][j] not in ["F", "|", "7", "."]):
    return "7"
  
  return VOID

flag = True
while flag:
  flag = False
  for i in range(N):
    for j in range(M):
      if maze[i][j] == VOID:
        maze[i][j] = check_pos(i, j)
        flag = maze[i][j] != VOID

  show_matrix()


# -- Part Two -- #
