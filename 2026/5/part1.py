from itertools import product

input = open("input.txt").readlines()
input = [i[1:-1] for i in input[0].strip().split(" ")]

perm = []
for i in range(3):
    perm.extend(list(product(input, repeat=i + 1)))

dist = {0: True}
for p in perm:
    scr = 0
    for i in p:
        if i == "bksp":
            a = str(scr)[:-1]
            if a == "":
                scr = 0
            else:
                scr = int(a)
        elif i == "oct":
            scr = int(oct(scr)[2:])
        elif i[0] == "*":
            scr *= int(i[1:])
        elif i[0] == "/":
            scr = int(scr / int(i[1:]))
        elif "->" in i:
            i = i.split("->")
            scr = int(str(scr).replace(i[0], i[1]))
        else:
            scr = int(str(scr) + i)
    dist[scr] = p

print(sum(dist.keys()))

# part 1: 27059
