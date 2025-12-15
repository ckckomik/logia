
def wybrzeze():
    n = 6
    limit_autostrad = 1
    miasta = [2, - 1, 5, 1 , 1, -1]
    dni = [[0 for j in range(n)]for i in range(limit_autostrad + 1)]

    for miasto in range(n):
        dni[0][miasto] = miasto

    for liczba_autostrad in range(1,limit_autostrad + 1):
        for miasto in range(n):
            dni[liczba_autostrad][miasto] = dni[liczba_autostrad - 1][miasto]

        for i in range(n):
            if miasta[i] > -1:
                dni[liczba_autostrad][miasta[i]] = min(dni[liczba_autostrad][miasta[i]],
                                               dni[liczba_autostrad - 1][i] + 1)
        for i in range(1,n):
            dni[liczba_autostrad][i] = min(dni[liczba_autostrad][i - 1] + 1,
                                           dni[liczba_autostrad][i])
   
    wynik = dni[limit_autostrad][n - 1]
    return wynik


print(wybrzeze())
    
    



































