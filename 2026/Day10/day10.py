
D = open("test.txt", "r").read().strip()
L = D.split("\n\n")

PATH = "."; CRYSTAL = "#"; ROBOT = "@"; SHELTER = "S"

boards = list(map(lambda x: list(map(list, x.split("\n"))), L))


# for board in boards:
#   for row in board:
#     print(*row)
#   print()
#   print("\n --- \n")


# -- Part One -- #

from collections import deque
coord = tuple[int, int]


def explore_board(start: coord, board: list[list[str]]) -> int:
  rows, cols = len(board), len(board[0])
  
  seen: set[coord] = set()
  stack: deque[tuple[coord, int]] = deque([[start, 0]])
  while stack:
    (i, j), step = stack.popleft()
    
    if board[i][j] == ROBOT:
      return step
    
    for ii, jj in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]:
      if 0 <= ii < rows and 0 <= jj < cols \
        and board[ii][jj] != CRYSTAL \
        and (ii, jj) not in seen:
        seen.add((ii, jj))
        stack.append([(ii, jj), step+1])
  
  raise Exception("Robot not found!")


def resolve_board(board: list[list[str]]) -> int:
  rows, cols = len(board), len(board[0])
  
  shelters = []
  for i in range(rows):
    for j in range(cols):
      if board[i][j] == SHELTER:
        shelters.append((i, j))        

  return sum(explore_board(s, board) for s in shelters)

final_result = 1
for board in boards:
  final_result *= resolve_board(board)

print(f"Part One: {final_result}")


# -- Part Two -- #


