
def sfeniczne():
##    n = 12
##    n = 40
##    n = 110
    n = 10_000
    temp = []
    statusy = [0] * 10_002
    najm1 = 10 ** 40
    najm2 = 10 ** 40
    najm3 = 10 ** 40
    pierwsze = []
 
    for i in range(2,10_000):
        if statusy[i] == 0:
            for j in range(i * 2, 10_000,i):
                statusy[j] = 1

    for i in range(2,10_000):
        if statusy[i] == 0:
            pierwsze.append(i)

    dl = len(pierwsze)
    for a in range(dl - 2):
        for b in range(a + 1,dl - 1):
            znalezione = 0
            for c in range(b + 1,dl):
                if znalezione >= 4:
                    break
                iloczyn = pierwsze[a] * pierwsze[b] * pierwsze[c]
                if iloczyn > n:
                    znalezione += 1
                    if iloczyn < najm1:
                        if najm1 < najm2:
                            najm2 = najm1
                            najm3 = min(najm2,najm3)
                        najm1 = iloczyn
                        temp.append(iloczyn)
                        continue
                    elif iloczyn < najm2:
                        if najm2 < najm3:
                            najm3 = najm2
                            najm3 = min(najm2,najm3)
                        najm2 = iloczyn
                        temp.append(iloczyn)
                        continue
                    elif iloczyn < najm3:
                        najm2 = iloczyn
                        temp.append(iloczyn)

    temp = sorted(temp)
    najm1 = temp[0]
    najm2 = temp[1]
    najm3 = temp[2]
    print(najm1,najm2,najm3)
    

sfeniczne()


































