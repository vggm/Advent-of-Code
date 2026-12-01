
D = open("input.txt", "r").read()
L = list(map(int, D.strip().split("\n")))


# --- Part One --- #

from collections import Counter
from functools import reduce

counter = Counter(L)
three_most_commons = list(map(lambda x: x[0], counter.most_common(3)))

ans = reduce(lambda result, current: result * current, three_most_commons)

print(f"Part one: {ans}")


# --- Part Two --- #

from heapq import heappush as push, heappop as pop
from collections import defaultdict

stack = []
number_frequency = defaultdict(int)
for number in L:
  number_frequency[number] += 1

for number, freq in number_frequency.items():
  push(stack, (freq, number))

three_least_commons = [pop(stack)[1] for _ in range(3)]

ans = reduce(lambda result, current: result * current, three_least_commons)
print(f"Part two: {ans}")
