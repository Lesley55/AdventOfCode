from itertools import product

input = open("input.txt").readlines()
input = "".join(input).replace("\n", "")

for i in range(len(input)):
    s = input[:i+1]

    j = 0
    while j < len(input):
        l = s[j % len(s)]
        if l != input[j]:
            if l == "?":
                s = s[:j % len(s)] + input[j] + s[j % len(s) + 1:]
            elif input[j] != "?":
                break
        j += 1
    else:
        print(i+1)
        break

# part 2: 1709
