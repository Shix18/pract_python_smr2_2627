LIMITE = 1000000

def divisores(num):
    lista = []
    for x in range(1, num):
        if num % x == 0:
            lista.append(x)
    return lista

sumas = [0] * (LIMITE + 1)
for d in range(1, LIMITE // 2 + 1):
    for multiplo in range(2 * d, LIMITE + 1, d):
        sumas[multiplo] += d

def amigos(a, b):
    if sumas[a] == b and sumas[b] == a:
        return True
    else:
        return False

parejas = []
for a in range(2, LIMITE + 1):
    b = sumas[a]
    if a < b <= LIMITE and amigos(a, b):
        parejas.append((a, b))

print(parejas)