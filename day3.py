def clean(value):
    aux = []
    for x in value:
        if x != "":
            aux.append(x)
    return aux

def number3_1():
    dataFile = open("data/day3.txt", "r")

    imp_triangles = 0

    for line in dataFile:
        line = line.replace("\n", "")
        v_line = clean(line.split("  "))
        i_sides = list(map(int, v_line))
        i_sides = sorted(i_sides)
        if i_sides[0] + i_sides[1] > i_sides[2]:
            imp_triangles += 1

    print("Day 3 part 1 result, the number of impossible triangles are " + str(imp_triangles))

number3_1()
