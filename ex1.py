def inputstrig()
    while 1:
        ch=int(input("ch="))
        if ' 'not in ch:continue
        ch1=ch.replace(" ","")
        if ch1.isalpha() and ch1.isupper():return(ch)
def different(ch):
    T=tuple()
    for c in ch:
        if c not in T and c1=' ': T+=(c,)
    return(T)
def goldletter(ch,T):
    lor=[]
    l=ch.split()
    for c in T:
        test=True
        for mot in i:
            if c not in mot:
                test = False
                break
        
        if test:
            lor.append(c)
    
    return lor
ch = InputString()
T = Different(ch)
Lgold = GoldLetter(ch, T)
if len(lor) == 0:
    print("No gold letter in CH")
else:
    print("The gold letters are:", ", ".join(lor))
        