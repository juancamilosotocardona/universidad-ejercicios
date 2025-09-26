# Función para agregar un producto
def agregar_producto(lista, nombre):
    producto = {"nombre": nombre, "calificaciones": []}
    lista.append(producto)
    print(f" Producto '{nombre}' agregado correctamente.")

# Función para agregar calificación
def agregar_calificacion(lista, nombre, calificacion):
    try:
        calificacion = int(calificacion)
        if calificacion < 1 or calificacion > 5:
            print(" La calificación debe estar entre 1 y 5.")
            return
    except ValueError:
        print(" Error: la calificación debe ser un número.")
        return

    for producto in lista:
        if producto["nombre"].lower() == nombre.lower():
            producto["calificaciones"].append(calificacion)
            print(f" Calificación {calificacion} agregada a '{nombre}'.")
            return
    print(f" El producto '{nombre}' no existe.")

# Función para mostrar promedios
def mostrar_promedios(lista):
    if not lista:
        print(" No hay productos registrados.")
        return

    print("\n--- Promedios de Calificaciones ---")
    for producto in lista:
        if producto["calificaciones"]:
            promedio = sum(producto["calificaciones"]) / len(producto["calificaciones"])
            print(f"{producto['nombre']}: {promedio:.2f} ")
        else:
            print(f"{producto['nombre']}: sin calificaciones")
    print("-----------------------------------")

# Menú principal
def menu():
    productos = [
        {"nombre": "Laptop", "calificaciones": [5, 4, 5]},
        {"nombre": "Celular", "calificaciones": [3, 4]}
    ]

    while True:
        print("\n--- MENÚ DE PRODUCTOS ---")
        print("1. Agregar producto")
        print("2. Agregar calificación")
        print("3. Mostrar promedios")
        print("4. Salir")

        opcion = input("Elija una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre del producto: ")
            agregar_producto(productos, nombre)
        elif opcion == "2":
            nombre = input("Ingrese el nombre del producto: ")
            calificacion = input("Ingrese la calificación (1-5): ")
            agregar_calificacion(productos, nombre, calificacion)
        elif opcion == "3":
            mostrar_promedios(productos)
        elif opcion == "4":
            print(" Saliendo del sistema de calificación...")
            break
        else:
            print(" Opción no válida. Intente de nuevo.")

# Ejecutar programa
menu()





