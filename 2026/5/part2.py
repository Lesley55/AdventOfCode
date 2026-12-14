from itertools import product

input = open("input.txt").readlines()
input = [i[1:-1] for i in input[0].strip().split(" ")]

dist = {0: True}
explore = [0]
while 0 < len(explore):
    p = explore.pop()
    for i in input:
        scr = p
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
        if scr > 9999:
            continue
        if not scr in dist:
            dist[scr] = True
            explore.append(scr)

print(sum(dist.keys()))

# part 2: 41879145
