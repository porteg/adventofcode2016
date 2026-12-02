import hashlib

def number5_1():
    doorId = "ugkcyxxp"
    index = 0 
    password = ""
    
    while len(password) < 8:
        current = doorId + str(index)
        hash = hashlib.md5(current.encode())
        hash_hex = hash.hexdigest()
        
        if hash_hex.startswith("00000"):
            password = password + hash_hex[5]
            
        index += 1
    
    print("Day 5 part 1, the password is " + password)
    
def number5_2():
    doorId = "ugkcyxxp"
    index = 0 
    password = ["","","","","","","",""] 
    
    while "" in password:
        current = doorId + str(index)
        hash = hashlib.md5(current.encode())
        hash_hex = hash.hexdigest()
        
        if (
            hash_hex.startswith("00000") and
            hash_hex[5].isnumeric() and
            int(hash_hex[5]) <= 7 and
            password[int(hash_hex[5])] == ""
        ):
            password[int(hash_hex[5])] = hash_hex[6]
            
        index += 1
    
    print("Day 5 part 2, the password is " + "".join(password))
        
number5_1()
number5_2()
        
        
        
        
    
    