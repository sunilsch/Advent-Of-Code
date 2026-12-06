nums = [int(x) for x in open('day1.txt').readlines()]
count = sorted([(nums.count(x),x) for x in set(nums)])
print("First star: ", count[-1][1]*count[-2][1]*count[-3][1])
print("Second star: ", count[0][1]*count[1][1]*count[2][1])