def addLetter(quantities, entry):
    letter, count = entry
    aux = quantities.copy()
    res = []

    added = False
    for i in range(0, len(aux)):
        l, c = aux[i]
        if count > c:
            res.append((letter, count))
            res.extend(aux[i:])
            added = True
            break
        elif count < c:            
            res.append((l, c))           
        else: 
            if letter < l:
                res.append((letter, count))
                res.extend(aux[i:])
                added = True
                break
            else:
                res.append((l, c))

    if not added:
        res.append((letter, count))

    return res

def decodeName(l_room_code, s_room_sector_id):
    decoded = ""
    id = int(s_room_sector_id)    
    a_code = ord('a')
    z_code = ord('z')
    num_letters = z_code - a_code + 1
    moveF = id % num_letters
    
    for letter in l_room_code:
        if letter == "-":
            decoded = decoded + " "
        else:
            letter_code = ord(letter)
            if letter_code + moveF <= z_code:
                decoded = decoded + chr(letter_code + moveF)
            else:
                rest = moveF - (z_code - letter_code)
                decoded = decoded + chr(a_code - 1 + rest)

    return decoded

def testChecksum(room_code, checksum):
    l_room_code = list(room_code)
    letters = set(l_room_code) # unique

    quantities = []
    for letter in letters:
        count = l_room_code.count(letter)
        quantities = addLetter(quantities, (letter, count))

    current_cs = ""
    for i in range(0, len(checksum)):
         current_cs = current_cs + quantities[i][0]

    return checksum == current_cs

def number4_1():
    dataFile = open("data/day4.txt", "r")

    total = 0
    for line in dataFile:
        s_line = line.replace("\n", "")
        v_line = s_line.split("[")

        checksum = v_line[-1]
        checksum = checksum[:-1]

        v_line = v_line[0].split("-")
        s_room_sector_id = v_line[-1]
        l_room_code = v_line[:-1]
        s_room_code = "".join(l_room_code)

        if testChecksum(s_room_code, checksum):
            total += int(s_room_sector_id)
            decodedName = decodeName("-".join(l_room_code), s_room_sector_id)

            if decodedName == "northpole object storage":
                finalId = s_room_sector_id

    print("Day 4 part 1 result is " + str(total))
    print("Day 4 part 2 result is " + finalId)

number4_1()