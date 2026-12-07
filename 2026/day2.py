m = {c: i for i, c in enumerate("roygbv")}
inp = [m[c] for c in open('day2.txt').read()]
inp2 = sorted(inp, key=lambda x: x or 6, reverse=True)
def calc(_inp):
    cur, ans = 0, 0
    for x in _inp:
        if x > cur:
            ans += x - cur
        elif x <= cur:
            ans += 6 - cur + x
        cur = x
    return cur, ans
print("First star: ", calc(inp))
print("Second star: ", calc(inp2))