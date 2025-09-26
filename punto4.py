def menu():
    lista = []  

    while True:
        print("-- MENÚ --")
        print("1. Agregar")
        print("2. Eliminar")
        print("3. Mostrar ítems")
        print("4. Salir")

        try:
            opcion = int(input("Ingresa la opción: "))
        except ValueError:
            print("Error: debes ingresar un número.")
            continue

        if opcion == 1:
            item = input("Agrega un ítem: ")
            lista.append(item)
            print(f" '{item}' agregado.")

        elif opcion == 2:
            item = input("Elimina un ítem: ")
            try:
                lista.remove(item)
                print(f" '{item}' eliminado.")
            except ValueError:
                print(" Ese ítem no está en la lista.")

        elif opcion == 3:
            if lista:
                print(" La lista es:", lista)
            else:
                print(" La lista está vacía.")

        elif opcion == 4:
            print(" Saliendo del programa...")
            break

        else:
            print(" Opción no válida.")
menu()


    

