
def poler(trasa):
    polozenie = [0,0] #szer,wys
    max_gora = 0
    min_gora = 0
    max_prawo = 0
    min_prawo = 0

    for i in range(len(trasa)):
        if trasa[i] == "p":
            polozenie[0] += 1
        if trasa[i] == "l":
            polozenie[0] -= 1
        if trasa[i] == "g":
            polozenie[1] += 1
        if trasa[i] == "d":
            polozenie[1] -= 1
        min_gora = min(min_gora,polozenie[1])
        max_gora = max(max_gora,polozenie[1])
        max_prawo = max(max_prawo,polozenie[0])
        min_prawo = min(min_prawo,polozenie[0])

    b1 = max_gora - min_gora
    b2 = max_prawo - min_prawo
    print(b1 * b2)


poler("ggdp")
poler("lllgpdddd")




































