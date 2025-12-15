from math import *

def zawody(rundy):
    litery = [chr(i + 65) for i in range(len(rundy[0]))]
    n = len(rundy)

    for i in range(n):
        runda = rundy[i]
        najm = min(runda)
        idx = runda.index(najm)
        litery.pop(idx)
        
    print(*litery)





zawody([[8,9]])
zawody([[4,0,2,1],[1,2,3],[2,1]])
print()
zawody([[1,2,3,4],[0,1,6],[25,4]]) # moj





















