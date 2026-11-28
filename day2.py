UP = "U"
DOWN = "D"
LEFT = "L"
RIGHT = "R"

def number2_1():
    grid = [
        [1,4,7],
        [2,5,8],
        [3,6,9]
    ]

    dataFile = open("data/day2.txt", "r")

    pos = [1, 1]
    code = ""

    for line in dataFile:
        line = line.replace("\n", "")
        l_line = list(line)
        for move in l_line:
            if move == UP:
                pos[1] = pos[1] - 1 if pos[1] > 0 else pos[1]
            if move == DOWN:
                pos[1] = pos[1] + 1 if pos[1] < len(grid) - 1 else pos[1]
            if move == LEFT:
                pos[0] = pos[0] - 1 if pos[0] > 0 else pos[0]
            if move == RIGHT:
                pos[0] = pos[0] + 1 if pos[0] < len(grid[0]) - 1 else pos[0] 

        code = code + str(grid[pos[0]][pos[1]])

    print("Result day 2 part 1: The code is " + str(code))

def number2_2():
    grid = [
        ["0", "0", "1", "0", "0"],
        ["0", "2", "3", "4", "0"],
        ["5", "6", "7", "8", "9"],
        ["0", "A", "B", "C", "0"],
        ["0", "0", "D", "0", "0"],
    ]    

    row = 2
    col = 0
    code = ""

    dataFile = open("data/day2.txt", "r")

    for line in dataFile:
        line = line.replace("\n", "")
        l_line = list(line)
        for move in l_line:
            if move == UP:
                row = row - 1 if row > 0 and grid[row - 1][col] != "0" else row
            if move == DOWN:
                row = row + 1 if row < len(grid) -1 and grid[row + 1][col] != "0" else row                
            if move == LEFT:
                col = col - 1 if col > 0 and grid[row][col - 1] != "0" else col                    
            if move == RIGHT:
                col = col + 1 if col < len(grid[0]) - 1 and grid[row][col + 1] != "0" else col
    
        code = code + str(grid[row][col])
    
    print("Result day 2 part 1: The code is " + str(code))


number2_1()
number2_2()
