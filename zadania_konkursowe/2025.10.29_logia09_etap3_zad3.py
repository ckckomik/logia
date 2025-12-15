
def LLLP(n):
    lustrzane = []
    statusy = [True for i in range(1001)]
    wynik = []

    for i in range(2,1000):
        if statusy[i]:
            for j in range(i * 2,1000,i):
                statusy[j] = False

    for i in range(100,1000):
        if statusy[i]:
            a = str(i)
            b = a[::-1]
            if statusy[int(b)] and a != b:
                lustrzane.append(a + b)
                
    return lustrzane[0:n]


print(LLLP(0))
print(LLLP(2))
print(LLLP(25))



































