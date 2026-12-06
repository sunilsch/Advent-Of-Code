from math import prod
grid = [x.split() for x in open('day6.txt').read().splitlines()]
ans = 0
for i in range(len(grid[0])):
    op = grid[-1][i]
    if op == '*':
        ans += prod(int(x[i]) for x in grid[:-1])
    else:
        ans += sum(int(x[i]) for x in grid[:-1])
print("First star: ", ans)