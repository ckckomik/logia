from math import *
import copy

def roznica(wczes,pozn):
    miedzy = 0
    if len(str(wczes)) == 3:
        godz_w = int(str(wczes)[0])
        min_w = int(str(wczes)[1:3])
    else:
        godz_w = int(str(wczes)[0:2])
        min_w = int(str(wczes)[2:4])
    if len(str(pozn)) == 3:
        godz_p = int(str(pozn)[0])
        min_p = int(str(pozn)[1:3])
    else:
        godz_p = int(str(pozn)[0:2])
        min_p = int(str(pozn)[2:4])
    miedzy += abs(godz_p - godz_w) * 60
    miedzy += abs(min_p - min_w)
    return miedzy

def tworzenie(dod,ile,godzina):
    if len(str(godzina)) == 3:
        godz = int(str(godzina)[0])
        minuty = int(str(godzina)[1:3])
    else:
        godz = int(str(godzina)[0:2])
        minuty = int(str(godzina)[2:4])
    if dod:
        minuty += ile
        godz += minuty // 60
        minuty = minuty % 60
    else:
        minuty -= ile
        while minuty < 0:
            minuty += 60
            godz -= 1
    if len(str(minuty)) == 1:
        minuty = "0" + str(minuty)
    return int(str(godz) + str(minuty))

def zatwierdzenie(kopia,wczes,ile):
    x = 1
    utworzony = tworzenie(True,ile,wczes)
    while True:
        if [1,utworzony] not in kopia and [2,utworzony] not in kopia and utworzony >= 500 and utworzony <= 2300:
            return utworzony
        dodanie = tworzenie(True,x,utworzony)
        if [1,dodanie] not in kopia and [2,dodanie] not in kopia and dodanie >= 500 and dodanie <= 2300:
            return dodanie
        odjecie = tworzenie(False,x,utworzony)
        if [1,odjecie] not in kopia and [2,odjecie] not in kopia and odjecie >= 500 and odjecie <= 2300:
            return odjecie
        x += 1  

def NRJ(rj):
    kopia = copy.copy(rj)
    for wcz in range(len(rj)):
        rodzaj = rj[wcz][0]
        for poz in range(wcz + 1,len(rj)):
            if rj[poz][0] == rodzaj:
                wczes = rj[wcz][1]
                pozn = rj[poz][1]
                miedzy = roznica(wczes,pozn)
                odjazd = zatwierdzenie(kopia,wczes,miedzy // 2)
                kopia.append([rodzaj,odjazd])
    kopia = sorted(kopia,key=lambda x: x[1])
    return kopia


print(NRJ([[1,700],[2,707],[1,720]]))
print(NRJ([[1,701],[2,710],[1,715],[2,720]]))
#własne
print(NRJ([[1,700],[2,707],[1,1720]]))


















