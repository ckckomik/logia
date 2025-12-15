from math import *

def ICP(x):
    if ("0" in x) or ("4" in x) or ("6" in x) or ("8" in x) or ("9" in x):
        return "fałsz"
    if x.count("2") == 1 and x.count("3") == 0 and x.count("5") == 0 and x.count("7") == 0:
        return "prawda"
    if x.count("2") == 0 and x.count("3") == 1 and x.count("5") == 0 and x.count("7") == 0:
        return "prawda"
    if x.count("2") == 0 and x.count("3") == 0 and x.count("5") == 1 and x.count("7") == 0:
        return "prawda"
    if x.count("2") == 0 and x.count("3") == 0 and x.count("5") == 0 and x.count("7") == 1:
        return "prawda"
    return "fałsz"



print(ICP("121"))
print(ICP("999"))
print("\n" + "dalej własne:")
print(ICP("11111111"))
print(ICP("10"))
print(ICP("22"))
print(ICP("1234567890"))
print(ICP("171"))























