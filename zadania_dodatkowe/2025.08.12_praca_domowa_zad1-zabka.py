
def zabka():
    k = int(input())
    lista = [i for i in range(k + 1)]
    skoki = list(map(int,input().split()))
    licznik = [0] * (k + 1)
    licznik[0] += 1

    for i in range(k):
        if licznik[i] == 0 and i > 0:
            continue
        for j in skoki:
            if j + i > k :
                break
            licznik[i + j] += 1

    licznik[-1] = 0
    for i in range(len(skoki)):
        licznik[-1] += licznik[k - skoki[i]]

    return licznik[-1]


print(zabka())
