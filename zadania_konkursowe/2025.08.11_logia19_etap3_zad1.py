
def dostawa(zamowienia,n):
    wynik = 0
    stos = [n] * 3
    zabraklo = False
    poprz = stos.copy()
    
    for i in range(len(zamowienia)):
        zamowienie = zamowienia[i]
        if zabraklo:
            stos = poprz.copy()
            zabraklo = False
        else:
            poprz = stos.copy()
            
        for j in range(len(zamowienie)):
            if stos[ord(zamowienie[j]) - 97] == 0:
                zabraklo = True
                wynik -= 1
                break
            
            stos[ord(zamowienie[j]) - 97] -= 1
  
        wynik += 1
        
    return (wynik)
      

print(dostawa (["abac", "baaba", "acac", "babc"],6))


































