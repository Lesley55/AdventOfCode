input = open("input.txt").readlines()[0]

pattern = "roygbv"
current = 0
total = 0

while len(input) > 0:
    for p in range(len(pattern)):
        if pattern[current - p] in input:
            i = input.index(pattern[current - p])
            input = input[:i] + input[i+1:]
            current = pattern.index(pattern[current - p])
            total += len(pattern) - p
            break

print(total)

# part 2: 6511
