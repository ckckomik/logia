from math import *

def najw_wartosc(plot):
    najw = max(plot)
    return najw

def usuwanie(plot,idx_do_spr):
    n = len(plot)
    idx_do_usuniecia = [(idx_do_spr-1)%n,idx_do_spr,(idx_do_spr+1)%n]
    wynik = []
    for i in range(n):
        if i not in idx_do_usuniecia:
            wynik.append(plot[i])

    return wynik
    
def plot_Zosi2():
    n = int(input())
    plot = list(map(int,input().split()))
    idx_najw = plot.index(najw_wartosc(plot))
    idxy_do_spr = [idx_najw-1,idx_najw,(idx_najw+1)%n]
    najlepszy_wynik = 0
    
    for idx in idxy_do_spr:
        nowy_plot = usuwanie(plot,idx)
        najw2 = max(nowy_plot)
        if plot[idx]+najw2 > najlepszy_wynik:
            najlepszy_wynik = plot[idx]+najw2

    return sum(plot) - najlepszy_wynik

def plot_Zosi():
    n = int(input())
    plot = list(map(int,input().split()))
    najw = 0
    idx_najw = 0
    najw2 = 0
    idx_najw2 = 0
    statusy = []

    for i in range(len(plot)):
        statusy.append([plot[i],True])

    for i in range(len(plot)):
        if plot[i] > najw:
            najw = plot[i]
            idx_najw = i
            
    statusy[idx_najw][1] = False

    for i in range(len(plot)):
        czy_sasiaduje = (i < len(plot)-1 and plot[i] > najw2 and statusy[i-1][1] and statusy[i+1][1] and statusy[i][1])
        czy_sasiaduje2 = (i == len(plot)-1 and statusy[i][1] and statusy[i-1][1] and statusy[0][1] and plot[i] > najw2)
        if  czy_sasiaduje or czy_sasiaduje2:
            najw2 = plot[i]
            idx_najw2 = i
            
    return (sum(plot) - najw - najw2)


print(plot_Zosi())



























