def odchudzanie(n,wagi):
    najw_roznica = 0
    sufi = wagi[-1]
    najw_waga = 0

    for i in range(n - 2,-1,-1):
        najw_waga = max(najw_waga,wagi[i])
        sufi = min(sufi,wagi[i+1])
        najw_roznica = max(najw_roznica,najw_waga-sufi)

    return najw_roznica
    

n = int(input())
wagi = list(map(int,input().split()))

n = 5
wagi = [6,7,5,4,2]
print(odchudzanie(n,wagi))

n = 5
wagi = [6,7,5,1,4,2]
print(odchudzanie(n,wagi))

n = 5
wagi = [1,7,5,4,2]
print(odchudzanie(n,wagi))

n = 5
wagi = [1,7,5,1,4,2]
print(odchudzanie(n,wagi))





























