import random

litere = "abcdefghiklmnopqrstwyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
cifre = "0123456789"
semne = "`~!@#$%^&*()-_=+[{]}\|;:',<.>/?]"
vector = [litere, cifre, semne]

def isStrong(passwd):
    l, c, s = False, False, False

    if len(passwd) < 10:
        return -1
    
    for letter in passwd:
        if letter in litere:
            l = True
        elif letter in cifre:
            c = True
        elif letter in semne:
            s = True
    
    if l and c and s:
        return 1
    return 0

def creareParola():
    parola = ""
    
    for _ in range(10): 
        ce_v = random.randint(0, 2)
        ce_c = random.randint(0, len(vector[ce_v]) - 1)
        parola += vector[ce_v][ce_c]

    while isStrong(parola) != 1:
        ce_v = random.randint(0, 2)
        ce_c = random.randint(0, len(vector[ce_v]) - 1)
        parola += vector[ce_v][ce_c]

    print(f"Parola ta este {parola}")

print("Bine ati venit la generatorul de parole!")
a = input("\nDaca doriti sa va creati o parola apasati Enter")
creareParola()