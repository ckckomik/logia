
def rekurencja(wyspa,trasa):
    if len(trasa) == 1:
        return 0
    cel = trasa[1]
    if wyspa == "Tenerife":
        if cel == "La Gomera":
            wynik = 28 + rekurencja(cel,trasa[1:len(trasa)])
        elif cel == "La Palma":
            wynik = 85 + rekurencja(cel,trasa[1:len(trasa)])
        else:
            wynik = 88 + rekurencja(cel,trasa[1:len(trasa)])\
                    
    elif wyspa == "La Gomera":
        if cel == "Tenerife":
            wynik = 28 + rekurencja(cel,trasa[1:len(trasa)])
        elif cel == "La Palma":
            wynik = 58 + rekurencja(cel,trasa[1:len(trasa)])
        else:
            wynik = 61 + rekurencja(cel,trasa[1:len(trasa)])
            
    elif wyspa == "La Palma":
        if cel == "Tenerife":
            wynik = 85 + rekurencja(cel,trasa[1:len(trasa)])
        elif cel == "La Gomera":
            wynik = 58 + rekurencja(cel,trasa[1:len(trasa)])
        else:
            wynik = 68 + rekurencja(cel,trasa[1:len(trasa)])

    elif wyspa == "El Hierro":
        if cel == "Tenerife":
            wynik = 88 + rekurencja(cel,trasa[1:len(trasa)])
        elif cel == "La Gomera":
            wynik = 61 + rekurencja(cel,trasa[1:len(trasa)])
        else:
            wynik = 68 + rekurencja(cel,trasa[1:len(trasa)])
    return wynik

def DT(trasa):
    if len(trasa) == 0:
        return 0
    return rekurencja(trasa[0],trasa)


print(DT([]))
print(DT(["Tenerife","La Gomera","El Hierro","La Palma","Tenerife"]))






















