def naj(napis):
    alfabet = ["a","ą","b","c","ć","d","e","ę","f","g","h","i","j","k","l","ł","m","n","ń","o","ó","p","r","s","ś","t","u","w","y","z","ź","ż"]
    najw  = 0
    najm = 32
    idx = 0

    for j in range(len(napis)):
        for i in range(32):
            if napis[idx] == alfabet[i]:
                if i > najw:
                    najw = i
                if i < najm:
                    najm = i
        idx += 1
    roznica = int(najw - najm)
    return alfabet[najm],alfabet[najw],roznica
                
napis = "abrakadabra"
print(*naj(napis))

napis = "żółw"
print(*naj(napis))

napis = "misiek"
print(*naj(napis))

napis = "Monika"
print(*naj(napis))
