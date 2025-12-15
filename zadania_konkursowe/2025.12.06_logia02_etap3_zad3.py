
def dwojkowanie(n):
    wynik = ""
    if n == 0:
        return "0"
    while n > 0:
        wynik = str(n % 2) + wynik
        n //= 2
    return wynik

def DŁMP(kd):
    maxi = 0
    zapis = dwojkowanie(kd)
    dl = 0
    for i in zapis:
        if i == "1":
            dl += 1
        else:
            maxi = max(maxi,dl)
            dl = 0
    maxi = max(dl,maxi)
    print(maxi)


DŁMP(31)
DŁMP(128239)
DŁMP(219)

















