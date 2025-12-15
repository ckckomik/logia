def rybki(n,ryby,kierunki):
    wynik = 0
    wprawo = []
    for i in range(len(ryby)):
        if kierunki[i] == 1:  
            wprawo.append(ryby[i])
        else:   
            if len(wprawo) == 0: 
                wynik += 1
            else: 
                while len(wprawo) > 0 and wprawo[-1] < ryby[i]:
                    wprawo.pop(-1)
                if len(wprawo) == 0:
                    wynik += 1

    wynik += len(wprawo)
    return wynik

n = int(input())
ryby = list(map(int,input().split()))
kierunki = list(map(int,input().split()))
print(rybki(n,ryby,kierunki))

##n = 5
##ryby = [4,3,2,1,5]
##kierunki = [0,1,0,0,1]
##print(rybki(n,ryby,kierunki)) #3
##
##n = 5
##ryby     = [4,1,2,3,8,7,5]   
##kierunki = [0,0,1,1,0,0,1]
##print(rybki(n,ryby,kierunki)) #3





















