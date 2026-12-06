inp = open('day2.txt').read()
m = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}
cur, ans = 0,0
for x in inp:
    x = m[x]
    if x > cur:
        ans += x-cur
    elif x <= cur:
        ans += 6-cur+x
        cur = 0
    cur = x
print("First star: ", ans)