from math import *

def SUM(liczby):
    sumy = []
    n = len(liczby)

    for pocz in range(n):
        for kon in range(pocz,n):
            sumy.append(sum(liczby[pocz : kon + 1]))

    print(sumy)
    
    licznik = 1
    while True:
        if licznik not in sumy:
            print(licznik)
            return
        licznik += 1
    


SUM([1,2,3,4,100])
##SUM([1,1,2,3,5,18,100])
##SUM([1,1,2,3,4,5,6,7,8,9,10,25,6,7,74,55,1000,400,500,340,890,896,344,654,
##    234,546,998,999])
