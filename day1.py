RIGHT = "R"
LEFT = "L"
X = 'X'
Y = 'Y'
MINUS_X = '-X'
MINUS_Y = '-Y'

def number1():
    dataFile = open("data/day1.txt", "r")

    instructions = dataFile.readline()
    instructions = instructions.replace("\n","")
    v_instructions = instructions.split(", ")

    current_x = 0
    current_y = 0
    axis = X

    visited = set()
    visited.add((current_x, current_y))

    rep_x = 0
    rep_y = 0
    found = False

    for instruction in v_instructions:
        direction = instruction[0]
        blocks = int(instruction[1:])

        orig_x = current_x
        orig_y = current_y

        if axis == X:            
            if direction == RIGHT:
                current_x += blocks
                axis = MINUS_Y
            else:
                current_x -= blocks            
                axis = Y
        elif axis == Y:
            if direction == RIGHT:
                current_y += blocks
                axis = X
            else:
                current_y -= blocks
                axis = MINUS_X
        elif axis == MINUS_X:
            if direction == RIGHT:
                current_x -= blocks
                axis = Y
            else:
                current_x += blocks
                axis = MINUS_Y
        else:
            if direction == RIGHT:
                current_y -= blocks
                axis = MINUS_X
            else:
                current_y += blocks
                axis = X          

        if not found:
            if orig_x == current_x:                 
                if current_y > orig_y:
                    for i in range(orig_y + 1, current_y + 1):      
                        if not (current_x, i) in visited:
                            visited.add((current_x, i))
                        else:
                            rep_x = current_x
                            rep_y = i
                            found = True
                            break
                else:
                    for i in range(current_y, orig_y):
                        if not (current_x, i) in visited:
                            visited.add((current_x, i))
                        else:
                            rep_x = current_x
                            rep_y = i
                            found = True
                            break
            else:
                if current_x > orig_x:
                    for i in range(orig_x + 1, current_x + 1):
                        if not (i, current_y) in visited:
                            visited.add((i, current_y))
                        else:
                            rep_x = i
                            rep_y = current_y
                            found = True
                            break
                else:
                    for i in range(current_x, orig_x):
                        if not (i, current_y) in visited:
                            visited.add((i, current_y))
                        else:
                            rep_x = i
                            rep_y = current_y
                            found = True
                            break

    distance = abs(current_x) + abs(current_y)

    print("Day 1 part 1 result: The sortest distance is " + str(distance))

    distance = abs(rep_x) + abs(rep_y)

    print("Day 1 part 2 result: The sortest distance is " + str(distance))

number1()