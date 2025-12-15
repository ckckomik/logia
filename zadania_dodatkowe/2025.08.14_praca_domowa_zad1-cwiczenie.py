
n = 6
k = 1
miasta = [2,-1,5,1,1,-1]
wynik = n - 1
temp = 0

for i in range(n):
    temp = i
    idx = i
    print("NOWA_PETLA")
    while idx < n:
        print(idx)
        if miasta[idx] > -1:
            idx = miasta[idx]
        else:
            idx += 1
        temp += 1
        
    wynik = min(temp,wynik) + 1
    
print(wynik)
