def InputString():
    while True:
        ch = input("Enter a string (lowercase letters and spaces only): ")
        valid = True
        
        for c in ch:
            if not (c == ' ' or ('a' <= c <= 'z')):
                valid = False
                break
        
        if valid and ch != "":
            return ch
        else:
            print("Invalid input. Try again.")
def InputKey():
    while True:
        key = input("Enter key (lowercase letters only): ")
        
        if key.isalpha() and key.islower():
            return key
        else:
            print("Invalid key. Try again.")
def CreateLM(ch, key):
    n = len(key)
    r = len(ch) % n
    if r != 0:
        ch += ' ' * (n - r)
    LM = []
    for i in range(0, len(ch), n):
        LM.append(list(ch[i:i+n]))
    
    return LM
def Encrypt(ch, key):
    LM = CreateLM(ch, key)
    n = len(key)
    
    Ch1 = ""
    
    for row in LM:
        for j in range(n):
            Ch1 += row[j] + key[j]
    
    return Ch1
def Decrypt(Ch1):
    Ch2 = ""
    
    for i in range(0, len(Ch1), 2):
        Ch2 += Ch1[i]
    
    return Ch2.rstrip() 
ch = InputString()
key = InputKey()
Ch1 = Encrypt(ch, key)
Ch2 = Decrypt(Ch1)
print("Encrypted string:", Ch1)
print("Decrypted string:", Ch2)