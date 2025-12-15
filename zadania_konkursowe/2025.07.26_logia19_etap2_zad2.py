
def przesun(od,ile,przystanki):
    licznik = ile
    idx = 0
    
    while licznik > 0:
        if przystanki[od + idx][1] == False:
            licznik -= 1

        idx += 1

    return od + idx

def x(przystanki,gdzie):
    wynik = 0
    for i in range(gdzie,len(przystanki)):
        if przystanki[i][1] == False:
            wynik += 1

    return wynik

def przedluz(przystanki,n):
     while len(przystanki)-akt < n:
                liczba_przyst = len(przystanki)
                
                for j in range(liczba_przyst-m*2-2, m*2-2):
                    przystanki.append(przystanki[j])




def tramwaj(m,n):
    wynik = ""
    przystanki = []
    akt = -1
    
    for i in range(m):
        przystanki.append([chr(i + 65),False])

    for i in range(m-2):
        przystanki.append(przystanki[-2-i*2])

    

    print(przystanki)

    
    for i in range(m):
        print(x(przystanki,akt))
        if x(przystanki,akt) < n:
            
           
                    
    print(przystanki)
        
    
##    print(przesun(akt,5,przystanki))



tramwaj(6,15)
##tramwaj(1,1)



































