
def tram(m,n):
    alfabet = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
    trasa = ""
    trasa_odwrot = ""
    wynik = ""
    
    for i in range(m):
        trasa += alfabet[i]
    
    droga = (trasa + trasa[1:len(trasa)]) * (n + 1)
    
    print(trasa,droga)
    

    
    for i in range(-1 + n,m*n,n):
        print(i)
        wynik += droga[i]

##    return
    print(wynik)



m = 6
n = 5
tram(m,n)





































