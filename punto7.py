def explorador_perfil():
    # Diccionario del perfil
    perfil = {"nombre": "Carlos", "edad": 28, "ciudad": "Bogotá"}

    # Mostrar las llaves del diccionario (información disponible)
    print("Información disponible:", list(perfil.keys()))

    # Mostrar los valores (datos del usuario)
    print("Datos del usuario:", list(perfil.values()))

    # Mostrar todo el perfil de manera elegante
    print("\n--- Perfil del Usuario ---")
    for clave, valor in perfil.items():
        print(f"{clave.capitalize()}: {valor}")

# Llamar a la función
explorador_perfil()
