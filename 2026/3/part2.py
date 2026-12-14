input = open("input.txt").readlines()

trees = []

for y in range(len(input)):
    for x in range(len(input[y])):
        if input[y][x] == "#":
            trees.append([y, x])

total = 0

for i in range(len(trees)):
    for j in range(i + 1, len(trees)):
        disty = abs(trees[i][1] - trees[j][1])
        distx = abs(trees[i][0] - trees[j][0])
        if trees[i][0] <= trees[j][0] and trees[i][1] < trees[j][1]:
            if [trees[i][0] + disty, trees[i][1] - distx] in trees and [trees[j][0] + disty, trees[j][1] - distx] in trees:
                total += 1

print(total)

# part 2: 1548
