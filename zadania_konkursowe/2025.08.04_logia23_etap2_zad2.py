
def kodowanie():
    n = int(input())
    slowa = []
    wynik = [""] * n
    
    for i in range(n):
        slowa.append(input())

    for i in range(n):
        wyraz = slowa[i]
        ile = [0] * 26
        for j in range(len(wyraz)):
            ile[ord(wyraz[j]) - 97] += 1
            
        for j in range(26):
            if j in [0,4,8,14,20,24]:
                if ile[j] == 1:
                    wynik[i] += chr(97 + j)
                elif ile[j] >1:
                    wynik[i] += chr(97 +j)
                    wynik[i] += str(ile[j])

        for j in range(26):
            if j not in [0,4,8,14,20,24]:
                if ile[j] == 1:
                    wynik[i] += chr(97 + j)
                elif ile[j] >1:
                    wynik[i] += chr(97 +j)
                    wynik[i] += str(ile[j])
            
    return wynik

        
print(*kodowanie(),sep="\n")





























