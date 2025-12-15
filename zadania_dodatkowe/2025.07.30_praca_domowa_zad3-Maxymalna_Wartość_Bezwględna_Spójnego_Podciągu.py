from math import *

def maksymalna_wartosc(nums):
    wynik = 0
    for i in range(len(nums)):
        suma = 0
        suma_max = 0
        for j in range(i,len(nums)):
            suma += nums[j]
            suma_max = max(abs(suma),suma_max)
            
        wynik = max(wynik,abs(suma_max))
        
    return wynik

nums = list(map(int,input().split()))

nums = [1,-3,2,3,-4]
print(maksymalna_wartosc(nums))

nums = [2, -5, 1, -4, 3, -2]
print(maksymalna_wartosc(nums))






































