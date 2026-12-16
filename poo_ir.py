import random


class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 50
        self.hambre = 50

    def comer(self):
        comida = random.randint(10, 25)
        self.hambre = self.hambre - comida
        if self.hambre < 0:
            self.hambre = 0
        print(self.nombre, "ha comido. Hambre reducida en", comida)

    def jugar(self):
        if self.energia >= 20:
            self.energia = self.energia - 20
            self.hambre = self.hambre + 15
            if self.hambre > 100:
                self.hambre = 100
            print(self.nombre, "ha jugado.")
        else:
            print(self.nombre, "está muy cansada para jugar.")

    def estado(self):
        print("Nombre:", self.nombre)
        print("Energía:", self.energia)
        print("Hambre:", self.hambre)


nombre = input("Nombre de tu mascota: ")
mi_mascota = Mascota(nombre)

while True:
    print("\n1. Comer  2. Jugar  3. Ver estado  4. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        mi_mascota.comer()
    elif opcion == "2":
        mi_mascota.jugar()
    elif opcion == "3":
        mi_mascota.estado()
    elif opcion == "4":
        break
    else:
        print("Opción no válida")