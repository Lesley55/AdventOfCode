from itertools import product

input = open("input.txt").readlines()

total = 0

for i in input:
    i = i.strip()
    s = set(list(i.replace("?", "")))
    found = False
    for j in range(1, len(i) + 1):
        p = list(product(s, repeat=j))
        for c in p:
            c = "".join(c)
            bar = ""
            while len(bar) < len(i):
                bar += c
            for k in range(len(i)):
                if i[k] != "?" and i[k] != bar[k]:
                    break
            else:
                total += j
                found = True
                break
        if found:
            break
    else:
        total += 1

print(total)

# part 1: 7993
