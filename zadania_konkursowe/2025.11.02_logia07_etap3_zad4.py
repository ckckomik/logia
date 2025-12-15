
def sumowanie(rzymskie):
    suma = 0
    for r in range(len(rzymskie)):
        liczba = rzymskie[r]
        for i in range(len(liczba)):
            znak = liczba[i]
            if znak == "M":
                suma += 1000
            elif znak == "D":
                suma += 500
            elif znak == "L":
                suma += 50
            elif znak == "V":
                suma += 5
            elif znak == "C":
                if i < len(liczba) - 1 and liczba[i + 1] in "MD":
                    suma -= 100
                else:
                    suma += 100
            elif znak == "X":
                if i < len(liczba) - 1 and liczba[i + 1] in "CL":
                    suma -= 10
                else:
                    suma += 10
            elif znak == "I":
                if i < len(liczba) - 1 and liczba[i + 1] in "VX":
                    suma -= 1
                else:
                    suma += 1
    return suma


def DODAJR(rzymskie):
    suma = sumowanie(rzymskie)
    zostalo = suma
    wynik = ""

    while zostalo > 0:
        if zostalo >= 1000:
            wynik += "M"
            zostalo -= 1000
            
        elif zostalo >= 900:
            wynik += "CM"
            zostalo -= 900
            
        elif zostalo >= 800:
            wynik += "DCCC"
            zostalo -= 800
            
        elif zostalo >= 700:
            wynik += "DCC"
            zostalo -= 700
            
        elif zostalo >= 600:
            wynik += "DC"
            zostalo -= 600
            
        elif zostalo >= 500:
            wynik += "D"
            zostalo -= 500
            
        elif zostalo >= 400:
            wynik += "CD"
            zostalo -= 400
            
        elif zostalo >= 300:
            wynik += "CCC"
            zostalo -= 300
            
        elif zostalo >= 200:
            wynik += "CC"
            zostalo -= 200

        elif zostalo >= 100:
            wynik += "C"
            zostalo -= 100
            
        elif zostalo >= 90:
            wynik += "XC"
            zostalo -= 90
            
        elif zostalo >= 80:
            wynik += "LXXX"
            zostalo -= 80
        
        elif zostalo >= 70:
            wynik += "LXX"
            zostalo -= 70

        elif zostalo >= 60:
            wynik += "LX"
            zostalo -= 60

        elif zostalo >= 50:
            wynik += "L"
            zostalo -= 50

        elif zostalo >= 40:
            wynik += "XL"
            zostalo -= 40

        elif zostalo >= 30:
            wynik += "XXX"
            zostalo -= 30

        elif zostalo >= 20:
            wynik += "XX"
            zostalo -= 20

        elif zostalo >= 10:
            wynik += "X"
            zostalo -= 10

        elif zostalo >= 9:
            wynik += "IX"
            zostalo -= 9

        elif zostalo >= 8:
            wynik += "VIII"
            zostalo -= 8

        elif zostalo >= 7:
            wynik += "VII"
            zostalo -= 7

        elif zostalo >= 6:
            wynik += "VI"
            zostalo -= 6

        elif zostalo >= 5:
            wynik += "V"
            zostalo -= 5

        elif zostalo >= 4:
            wynik += "IV"
            zostalo -= 4

        elif zostalo >= 3:
            wynik += "III"
            zostalo -= 3

        elif zostalo >= 2:
            wynik += "II"
            zostalo -= 2

        elif zostalo >= 1:
            wynik += "I"
            zostalo -= 1

    print(wynik)



DODAJR(["I","II","III"])
DODAJR(["MCMXCIX","I","VII"])


























