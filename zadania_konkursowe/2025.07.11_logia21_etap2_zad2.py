from math import *

def papadam():
    napis=input()
    wyraz="papadam"
    znak=0
    szukany_znak=wyraz[znak]
    wynik=0
    
    for i in range(len(napis)):
        if szukany_znak=="m" and napis[i]==szukany_znak:
            wynik+=1
            znak=0
        if szukany_znak==napis[i]:
            znak+=1
            szukany_znak=wyraz[znak]
    print(wynik)

papadam()





















