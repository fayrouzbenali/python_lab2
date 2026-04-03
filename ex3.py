def InputNbAbonnes():
    while True:
        try:
            N = int(input("Enter number of customers (N > 100): "))
            if N > 100:
                return N
            else:
                print("N must be greater than 100.")
        except:
            print("Invalid input. Enter an integer.")
def FillListeID(N):
    LM = []
    
    while len(LM) < N:
        ID = input(f"Enter ID {len(LM)+1}: ")
        if ID.isalnum():
            if ID not in LM:  
                LM.append(ID)
            else:
                print("ID already exists.")
        else:
            print("Invalid ID. Use only letters and digits.")
    
    return LM
for c in reversed(ID):
        if c.isdigit():
            digits += c
    
    if digits == "":
        digits = "0"
    total = 0
    
    while digits != "":
        s = 0
        for d in digits:
            s += int(d)
        
        total += s
        digits = digits[1:]
    
    return total
def FillListeCode(LM):
    LC = []
    
    for ID in LM:
        LC.append(PromoCode(ID))
    
    return LC
def DisplayWinnerId(LM, LC):
    max_code = max(LC)
    
    print("Winner ID(s):")
    
    for i in range(len(LM)):
        if LC[i] == max_code:
            print(LM[i])
    
    print("Maximum promotion code:", max_code)
N = InputNbAbonnes()
LM = FillListeID(N)
LC = FillListeCode(LM)
DisplayWinnerId(LM, LC)