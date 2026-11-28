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

def number3_2():
    dataFile = open("data/day3.txt", "r")

    grid = [
        [],
        [],
        []
    ]

    for line in dataFile:
        line = line.replace("\n", "")
        v_line = clean(line.split("  "))
        i_sides = list(map(int, v_line))

        for i in range(0, len(i_sides)):
            grid[i].append(i_sides[i])

    imp_triangles = 0
    i = 0
    while i < len(grid[0]) - 2:
        for j in range(0, len(grid)):
            triangle = sorted(grid[j][i:i+3])
            if triangle[0] + triangle[1] > triangle[2]:
                imp_triangles += 1
        i += 3

    print("Day 3 part 2 result, the number of impossible triangles are " + str(imp_triangles))
        

number3_1()
number3_2()
