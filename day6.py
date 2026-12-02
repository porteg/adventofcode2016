def number6():
    dataFile = open("data/day6.txt", "r")
    
    message = []
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        l_line = list(s_line)
        
        if len(message) == 0:
            for x in l_line:
                message.append([x])
        else:
            for i in range(0, len(message)):
                message[i].append(l_line[i])
    
    final_message_1 = ""
    final_message_2 = ""
    for i in range(0, len(message)):
        m, l = mostAndLeastCommon(message[i])
        final_message_1 += m
        final_message_2 += l
        
    print("Day 6 part 1 result is " + final_message_1)
    print("Day 6 part 2 result is " + final_message_2)
    
def mostAndLeastCommon(s_list):
    values = set(s_list)
    mostCommonLetter = ""
    leastCommonLetter = ""
    most_current_value = -1
    least_current_value = -1
    
    for value in values:
        aux = s_list.count(value)
        if aux > most_current_value:
            mostCommonLetter = value
            most_current_value = s_list.count(value)
        if least_current_value == -1 or aux < least_current_value:
            leastCommonLetter = value
            least_current_value = s_list.count(value)     
        
    return (mostCommonLetter, leastCommonLetter)

number6()