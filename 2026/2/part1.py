input = open("input.txt").readlines()[0]

pattern = "roygbv"
current = 0
total = 0

for i in input:
    for j in range(1, len(pattern) + 1):
        if i == pattern[(current + j) % len(pattern)]:
            total += j
            current += j
            break

print(total)

# part 1: 3958
