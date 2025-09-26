def dividir():
    try:
        numerador=int(input("ingrese el numerador: "))
        denominador=int(input("ingrese el denominador: "))
        resultado=numerador/denominador
        print("el resultado es:" , resultado)
    except ZeroDivisionError:
        print("no es posible dividir por cero")
    except ValueError:
        print("un numero real o entero")
dividir()


