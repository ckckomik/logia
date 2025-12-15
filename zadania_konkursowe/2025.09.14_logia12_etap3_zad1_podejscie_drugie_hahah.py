from math import *

def SUM(liczby):
    res = 1
    umiemy_do = res - 1

    for i in range(len(liczby)):
        if liczby[i] > res:
            return res
        res += liczby[i]

    return res


print(SUM([1,2,3,4,100]))
print(SUM ([1 ,1 ,2 ,3 ,5 ,18 ,21]))
