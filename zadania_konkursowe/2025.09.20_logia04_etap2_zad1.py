def KK(gra):
    if (abs(gra.count("x") - gra.count("o"))) > 1:
        return "fałsz"
    return "prawda"


print(KK("xwxoxooww"))
print(KK("xxwowowwo"))
print(KK("xxoowooww"))
