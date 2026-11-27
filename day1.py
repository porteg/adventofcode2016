RIGHT = "R"
LEFT = "L"
X = 'X'
Y = 'Y'
MINUS_X = '-X'
MINUS_Y = '-Y'

def number1_1():
    dataFile = open("data/day1.txt", "r")

    instructions = dataFile.readline()
    instructions = instructions.replace("\n","")
    v_instructions = instructions.split(", ")

    current_x = 0
    current_y = 0
    axis = X

    for instruction in v_instructions:
        direction = instruction[0]
        blocks = int(instruction[1:])

        if axis == X:            
            if direction == RIGHT:
                print (" => ")
                current_x += blocks
                axis = MINUS_Y
            else:
                print (" <= ")
                current_x -= blocks            
                axis = Y
        elif axis == Y:
            if direction == RIGHT:
                print (" ^ ")
                current_y += blocks
                axis = X
            else:
                print (" v ")
                current_y -= blocks
                axis = MINUS_X
        elif axis == MINUS_X:
            if direction == RIGHT:
                print (" <= ")
                current_x -= blocks
                axis = Y
            else:
                print (" => ")
                current_x += blocks
                axis = MINUS_Y
        else:
            if direction == RIGHT:
                print (" v ")
                current_y -= blocks
                axis = MINUS_X
            else:
                print (" ^ ")
                current_y += blocks
                axis = X

    distance = abs(current_x) + abs(current_y)

    print("Day 1 result: The sortest distance is " + str(distance))

number1_1()