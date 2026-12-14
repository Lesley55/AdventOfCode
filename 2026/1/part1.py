input = open("input.txt")

input = [int(i.strip()) for i in input.readlines()]
occ = []
for i in list(set(input)):
    occ.append([input.count(i), i])
occ.sort(key=lambda x: x[0])

part1 = 1
for i in occ[-3:]:
    part1 *= i[1]

part2 = 1
for i in occ[:3]:
    part2 *= i[1]

print(part1)
print(part2)

# part 1: 11420235
# part 2: 54025476
