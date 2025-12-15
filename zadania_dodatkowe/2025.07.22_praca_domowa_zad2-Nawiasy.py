def nawiasy(ciag):
    stos = []
    czy_popr = True
    idx = 0
    for i in ciag:
        if i == "{" or i == "[" or i == "(":
            stos.append(i)
        if i == "}":
            if len(stos) > 0:
                if stos.pop(-1) != "{":
                    czy_popr =  False
            else:
                czy_popr =  False
        if i == "]":
            if len(stos) > 0:
                    if stos.pop(-1) != "[":
                        czy_popr =  False
            else:
                czy_popr =  False
        if i == ")":
            if len(stos) > 0:
                if stos.pop(-1) != "(":
                    czy_popr =  False
            else:
                czy_popr =  False
                    
    if len(stos) > 0:
        czy_popr =  False
    
    return czy_popr
    
ciag = input()
print(nawiasy(ciag))

##ciag = "[[[()]]{}}"  #zle 
##print(nawiasy(ciag))
##
##ciag = "([{}{}])"  #oks 
##print(nawiasy(ciag))
##
##ciag = "[(}{)]"  #zle 
##print(nawiasy(ciag))
##
##ciag = "[()()[]]"  #oks 
##print(nawiasy(ciag))
##
##ciag = "]]]]]]"  #zle 
##print(nawiasy(ciag))




















