def analizador_frecuencias():
    # Lista de números
    numeros = [1, 5, 2, 5, 8, 5, 3]

    # Pedir al usuario un número
    try:
        num = int(input("Ingresa un número para buscar: "))
    except ValueError:
        print("Error: Debes ingresar un número entero.")
        return  # Sale de la función si no es número válido

    # encontar cuántas veces aparece
    frecuencia = numeros.count(num)
    print(f"El número {num} aparece {frecuencia} veces en la lista.")

    # Buscar la primera aparición
    try:
        posicion = numeros.index(num)
        print(f"La primera aparición de {num} está en la posición {posicion}.")
    except ValueError:
        print(f"El número {num} no se encuentra en la lista.")

# Llamar la función
analizador_frecuencias()
