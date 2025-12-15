import copy

def MAXJ(latarnie):
    swiatlosci = copy.deepcopy(latarnie)
    dl_rzedu = len(latarnie[0])
    n = len(latarnie)
    
##    print(swiatlosci)
    for i in range(n): # wier
        for j in range(dl_rzedu): # element
            if i != 0:
                swiatlosci[i-1][j] += latarnie[i][j] / 2 #nad
                if j != dl_rzedu - 1:
                    swiatlosci[i-1][j + 1] += latarnie[i][j]/3 #skos,prawo,gora
                if j != 0:
                    swiatlosci[i-1][j - 1] += latarnie[i][j]/3 #skos,lewo,gora
            if i < n-1:
                swiatlosci[i+1][j] += latarnie[i][j] / 2 #pod
                if j != dl_rzedu - 1:
                    swiatlosci[i+1][j + 1] += latarnie[i][j]/3 #skos,prawo,dol
                if j != 0:
                    swiatlosci[i+1][j - 1] += latarnie[i][j]/3 #skos,lewo,dol
            if j != 0:
                swiatlosci[i][j-1] += latarnie[i][j]/2 # lewo
            if j < dl_rzedu - 1:
                swiatlosci[i][j+1] += latarnie[i][j]/2 # prawo
    najw = 0
    for i in range(n):
        for j in range(dl_rzedu):
            if swiatlosci[i][j] > najw:
                wynik = [i+1,j+1]
                najw = swiatlosci[i][j]
            
    print(wynik)


MAXJ([[1,2,3,2],[0,0,1,2]])
MAXJ([[8,1,1],[4,6,0],[6,2,1]])
MAXJ([[1],[6],[3],[5],[3]])




