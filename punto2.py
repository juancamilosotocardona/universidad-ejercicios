def calcular_edad():
    try:
        año_actual=2025
        edad=int(input("ingrese su año de nacimiento: "))
        resultado=año_actual-edad
        print("su edad es:" , resultado )
    except ValueError:
        print("ingrese un numero entero")
calcular_edad()
