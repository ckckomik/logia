from math import *

def kodowanie():
    n = int(input())
    slowa = []
    wyniki = [""] * n
    
    for i in range(n):
        slowa.append(input()) 

    for i in range(len(slowa)):
        ile = [0] * 26
        wyraz = slowa[i]
        for j in range(len(wyraz)):
            ile[ord(wyraz[j])-97] += 1

        for k in range(26):
            if (chr(k+97) == "a" or chr(k+97) == "e" or chr(k+97) == "i" or chr(k+97) == "o" or chr(k+97) == "u" or chr(k+97) == "y") and ile[k] > 1:
                wyniki[i] += chr(k+97)
                wyniki[i] += str(ile[k])
                ile[k] = False
            elif (chr(k+97) == "a" or chr(k+97) == "e" or chr(k+97) == "i" or chr(k+97) == "o" or chr(k+97) == "u" or chr(k+97) == "y") and ile[k] == 1:
                wyniki[i] += chr(k+97)
                ile[k] = False

        for a in range(26):
            if ile[a] != False and ile[a] > 1:
                wyniki[i] += chr(a + 97)
                wyniki[i] += str(ile[a])
            if ile[a] != False and ile[a] == 1:
                wyniki[i] += chr(a + 97)

    for i in range(n):
        print(wyniki[i])


kodowanie()

##def kodowanie():
##    n = int(input())
##    slowa = []
##    wyniki = [""] * n
##    
##    for i in range(n):
##        slowa.append(input())
##
##    for i in range(len(slowa)):
##        slowa[i] = sorted(slowa[i])
##        
##    for i in range(len(slowa)):
##        wyraz = slowa[i]
##        samogloski = ""
##        for j in range(len(wyraz)):
##            if wyraz[j] == "a" or wyraz[j] == "e" or wyraz[j] == "i" or wyraz[j] == "o" or wyraz[j] == "u" or wyraz[j] == "y":
##                samogloski += wyraz[j]
##                
##        for idx in range(-1,-len(wyraz)-1,-1):
####            print(idx)
##            if wyraz[idx] == "a" or wyraz[idx] == "e" or wyraz[idx] == "i" or wyraz[idx] == "o" or wyraz[idx] == "u" or wyraz[idx] == "y":
##                wyraz[idx] = False
##        samogloski = sorted(samogloski)
##
##        ile = [0] * 6
##        for x in range(len(samogloski)):
##            if samogloski[x] == "a":
##                ile[0] += 1
##            if samogloski[x] == "e":
##                ile[1] += 1
##            if samogloski[x] == "i":
##                ile[2] += 1
##            if samogloski[x] == "o":
##                ile[3] += 1
##            if samogloski[x] == "u":
##                ile[4] += 1
##            if samogloski[x] == "y":
##                ile[5] += 1
##                
##        for y in range(6):
##            if ile[y] == 1:
##                wyniki[i] += 
##        for m in range(len(wyraz)):
##            if wyraz[m] != False:
##                wyniki[i] += wyraz[m]
##        
##        print(samogloski,wyraz)
##        print(wyniki)
##        break

        

##kodowanie()






##def samogloski(wyraz):
##    wynik = []
##    for i in range(len(wyraz)):
##        if wyraz[i] == "a":
##            wynik.insert(wyraz[i])
##        elif wyraz[i] == "e":
##            while wyraz[i] != "a":
##            
##        elif wyraz[i] == "i":
##
##        elif wyraz[i] == "o":
##
##        elif wyraz[i] == "u":
##
##        elif wyraz[i] == "y":
##
##
##def kodowanie():
##    n = int(input())
##    slowa = []
##    wyniki = [""] * n
##    
##    for i in range(n):
##        slowa.append(input())
##
##    for i in range(n):
##        liczba_wyst = [0] * 26
##        czy_bylismy = [False] * 26
##        wyraz = sorted(slowa[i])
##        for j in range(len(wyraz)):
##            liczba_wyst[ord(wyraz[j])-97] += 1
##
##        for k in range(len(wyraz)):
##            if liczba_wyst[ord(wyraz[k])-97] > 1 and czy_bylismy[ord(wyraz[k])-97] == False:
##                wyniki[i] += wyraz[k]
##                wyniki[i] += str(liczba_wyst[ord(wyraz[k])-97])
##                czy_bylismy[ord(wyraz[k])-97] = True
##            elif liczba_wyst[ord(wyraz[k])-97] == 1 and czy_bylismy[ord(wyraz[k])-97] == False:
##                wyniki[i] += wyraz[k]
##
##    print(wyniki[0])
##
##
##kodowanie()

































