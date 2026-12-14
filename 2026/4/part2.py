from itertools import product

input = open("input.txt").readlines()
input = "".join(input).replace("\n", "")

s = "roygbv"
found = False
for j in range(len(s), len(input) + 1):
    p = list(product(s, repeat=j))
    for c in p:
        c = "".join(c)
        n = 0
        while n < len(input):
            if c[n % len(c)] != input[n] and input[n] != "?":
                break
            n += 1
        else:
            print(j)
            found = True
            break
    if found:
        break

# part 2: 
