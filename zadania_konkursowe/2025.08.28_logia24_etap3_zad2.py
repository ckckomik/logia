
def prawie_anagramy():
    napis1 = input()
    napis2 = input()
    dl1 = len(napis1)
    dl2 = len(napis2)
    zlicz1 = [0] * 26
    zlicz2 = [0] * 26
    napis1_ma_wiecej = 0
    napis2_ma_wiecej = 0

    if abs(dl1 - dl2) > 1:
        return "nie"

    for i in range(dl1):
        zlicz1[ord(napis1[i]) - 97] += 1

    for i in range(dl2):
        zlicz2[ord(napis2[i]) - 97] += 1
    
    if dl1 == dl2:
        for i in range(26):
            if napis1_ma_wiecej > 1 or napis2_ma_wiecej > 1:
                return "nie"
            if zlicz2[i] > zlicz1[i]:
                napis1_ma_wiecej += 1
                idx1 = i
            if zlicz1[i] > zlicz2[i]:
                napis2_ma_wiecej += 1
                idx2 = i    
        return "tak " + chr(idx2 + 97) + " na " + chr(97 + idx1)

    elif dl1 > dl2:
        for i in range(26):
            if napis1_ma_wiecej > 1:
                return "nie"
            if zlicz1[i] > zlicz2[i]:
                napis1_ma_wiecej += 1
                idx1 = i
        return "tak" + " nadmiar " + chr(97 + idx1)

    else:
        for i in range(26):
            if napis2_ma_wiecej > 1:
                return "nie"
            if zlicz2[i] > zlicz1[i]:
                napis2_ma_wiecej += 1
                idx2 = i
        return "tak " + "brak " + chr(97 + idx2)

    return "nie"


print(prawie_anagramy())




































