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
        
number5_1()
        
        
        
        
    
    