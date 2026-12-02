def number6_1():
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
    
    final_message = ""
    for i in range(0, len(message)):
        final_message += mostCommon(message[i])
        
    print("Day 6 part 1 result is " + final_message)
    
def mostCommon(s_list):
    values = set(s_list)
    current_letter = ""
    current_value = -1
    
    for value in values:
        aux = s_list.count(value)
        if aux > current_value:
            current_letter = value
            current_value = s_list.count(value)
            
    return current_letter

number6_1()