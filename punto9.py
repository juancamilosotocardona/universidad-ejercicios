# Función para agregar un contacto
def agregar_contacto(lista):
    nombre = input("Ingrese el nombre: ")
    try:
        telefono = int(input("Ingrese el teléfono: "))
        contacto = {"nombre": nombre, "telefono": str(telefono)}
        lista.append(contacto)
        print(f" Contacto '{nombre}' agregado correctamente.")
    except ValueError:
        print(" Error: el teléfono debe ser un número.")

# Función para eliminar un contacto
def eliminar_contacto(lista):
    nombre = input("Ingrese el nombre del contacto a eliminar: ")
    for contacto in lista:
        if contacto["nombre"].lower() == nombre.lower():
            lista.remove(contacto)
            print(f" Contacto '{nombre}' eliminado correctamente.")
            return
    print(f"El contacto '{nombre}' no se encontró en la lista.")

# Función para mostrar contactos
def mostrar_contactos(lista):
    if not lista:
        print("📭 No hay contactos guardados.")
        return
    print("\n--- Lista de Contactos ---")
    for i, contacto in enumerate(lista, start=1):
        print(f"{i}.")
        for clave, valor in contacto.items():
            print(f"   {clave.capitalize()}: {valor}")
    print("--------------------------")

# Menú principal
def menu():
    contactos = [
        {"nombre": "Ana", "telefono": "3101234567"},
        {"nombre": "Luis", "telefono": "3159876543"}
    ]

    while True:
        print("\n--- MENÚ DE CONTACTOS ---")
        print("1. Agregar contacto")
        print("2. Eliminar contacto")
        print("3. Mostrar contactos")
        print("4. Salir")

        opcion = input("Elija una opción: ")

        if opcion == "1":
            agregar_contacto(contactos)
        elif opcion == "2":
            eliminar_contacto(contactos)
        elif opcion == "3":
            mostrar_contactos(contactos)
        elif opcion == "4":
            print(" Saliendo del gestor de contactos...")
            break
        else:
            print(" Opción no válida. Intente de nuevo.")

# Ejecutar el programa
menu()
