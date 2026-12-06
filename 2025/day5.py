inp = open('day5.txt').read()
fresh, available = inp.split('\n\n')
fresh = sorted([tuple(int(y) for y in x.split('-')) for x in fresh.split()])
available = [int(x) for x in available.split()]
merged = []
for s, e in fresh:
    if not merged or s > merged[-1][1] + 1:
        merged.append([s, e])
    else:
        merged[-1][1] = max(merged[-1][1], e)
print("First star: ", sum(1 for x in available if any(f[0] <= x <= f[1] for f in fresh)))
print("Second star; ", sum(e - s + 1 for s, e in merged))