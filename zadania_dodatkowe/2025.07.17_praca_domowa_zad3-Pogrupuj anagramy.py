def porownaj(lista1,lista2):
    if lista1 == lista2:
        return True
    else:
        return False

def pogrupuj(n,slowa):
    lista_slow = slowa.split()
    slownik = []
    for i in lista_slow:
        slownik.append([i,sorted(i),True])
        
    for i in range(len(slownik)-1):
        if slownik[i][2] == False:
            continue
        
        if slownik[i][2] == True:
            print(slownik[i][0],end = ' ')
        
        for j in range(i+1,len(slownik)):
            if porownaj(slownik[i][1],slownik[j][1]):
                slownik[j][2] = False
                print(slownik[j][0],end=' ')
        print()

n = int(input())
slowa = input()
pogrupuj(n,slowa)



































