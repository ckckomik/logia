from turtle import *

def rys(kod):
    speed(0)
    a = 10
    wschod = heading()
    lt(90)
    polnoc = heading()
    lt(90)
    zachod = heading()
    lt(90)
    poludnie = heading()
    
    setheading(polnoc)

    for i in range(0,len(kod),2):
        if kod[i] == "G":
            setheading(polnoc)
            fd(a * int(kod[i + 1]))
        elif kod[i] == "D":
            setheading(poludnie)
            fd(a * int(kod[i + 1]))
        elif kod[i] == "L":
            setheading(zachod)
            fd(a * int(kod[i + 1]))
        else:
            setheading(wschod)
            fd(a * int(kod[i + 1]))

    hideturtle()


##rys("G1P2G1P2D2")
##rys("G1L1D1P1D1")
##rys("D5L5G5P5")
rys("G1P1D1P1G1P1D1P1G1P1D4L5G2")
























