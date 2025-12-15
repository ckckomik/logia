

def neon(rzedy):
    maxi = 0
    n = len(rzedy)

    for i in range(n):
        for j in range(n):
            kandydat = rzedy[i][j]
            for sasiad_wier in range(j+1,n):
                kandydat += 2
                kandydat += rzedy[i][sasiad_wier]
                maxi = max(maxi,kandydat)
                kandydat -= rzedy[i][sasiad_wier]
                
            kandydat = rzedy[i][j]
            
            for sasiad_kol in range(i+1,n):
                kandydat += 2
                kandydat += rzedy[sasiad_kol][j]
                maxi = max(maxi,kandydat)
                kandydat -= rzedy[sasiad_kol][j]
    print(maxi)


neon([[1,9,2],[3,8,3],[2,1,1]])
neon([[1,2,1,2],[7,1,7,1],[1,1,1,1],[3,3,3,3]])



























