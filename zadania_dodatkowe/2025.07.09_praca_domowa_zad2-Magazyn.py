from math import *

def magazyn1():
    n=int(input())
    co_jest=[]
    ile=[]
    for i in range(n):
        teraz=input().split()
        czy=False
        if teraz[0]=="DOSTAWA":
            for j in range(len(co_jest)):
                if teraz[1]==co_jest[j]:
                    ile[j]+=int(teraz[2])
                    czy=True
                    break
            if czy==False:
                co_jest.append(teraz[1])
                ile.append(int(teraz[2]))       
        else:
            czy_jest=False  
            for k in range(len(co_jest)): 
                #jesli nie wejdzie do petli->Nic nie ma jeszcze w magazynie
                czy_jest=False
                if co_jest[k]==teraz[1] and ile[k]>=int(teraz[2]):
                        print("TAK")
                        ile[k]-=int(teraz[2])
                        czy_jest=True
                        break
            if czy_jest==False:
                print("NIE")

def magazyn2():
    n = int(input())
    slownik = dict()
    for i in range(n):
        wiersz = input().split()
        if wiersz[0]=="DOSTAWA":
            if wiersz[1] not in slownik:
                slownik[wiersz[1]]=int(wiersz[2])
            else:
                slownik[wiersz[1]]+=int(wiersz[2])
        else:
            if slownik.get(wiersz[1],0)>=int(wiersz[2]):
                print("TAK")
                slownik[wiersz[1]]-=int(wiersz[2])
            else:
                print("NIE")

magazyn2()













