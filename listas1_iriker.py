numeros = []
cantidad = int(input("Cuántos números quieres introducir: "))
for i in range(cantidad):
    numero = int(input("Número: "))
    numeros.append(numero)

print(sorted(numeros))
print(sorted(numeros, reverse=True))