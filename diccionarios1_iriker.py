agenda = {}
opcion = ""

while opcion != "5":
    print("1. Añadir")
    print("2. Buscar")
    print("3. Borrar")
    print("4. Listar")
    print("5. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        agenda[nombre] = telefono
    elif opcion == "2":
        nombre = input("Nombre a buscar: ")
        if nombre in agenda:
            print(nombre, "->", agenda[nombre])
        else:
            print("No existe ese contacto")
    elif opcion == "3":
        nombre = input("Nombre a borrar: ")
        if nombre in agenda:
            del agenda[nombre]
            print("Contacto borrado")
        else:
            print("No existe ese contacto")
    elif opcion == "4":
        for nombre, telefono in agenda.items():
            print(nombre, "->", telefono)
    elif opcion == "5":
        print("Adiós")
    else:
        print("Opción no válida")