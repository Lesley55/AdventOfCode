input = open("input.txt").readlines()

trees = []

for y in range(len(input)):
    for x in range(len(input[y])):
        if input[y][x] == "#":
            trees.append([y, x])

total = 0

for i in range(len(trees)):
    for j in range(i + 1, len(trees)):
        if trees[i][0] == trees[j][0]:
            dist = abs(trees[i][1] - trees[j][1])
            if [trees[i][0] + dist, trees[i][1]] in trees and [trees[j][0] + dist, trees[j][1]] in trees:
                total += 1

print(total)

# part 1: 336
