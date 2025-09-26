def obtener_elemento(lista):
    try:
        indice=int(input(f"ingrese el indice entre 0 y {len(lista)-1}:"))
        print(f"el inidce que consultaste es {indice} es: {lista[indice]}")
    except ValueError:
        print("ingrese un numero entero")
    except IndexError:
        print("el indice esta fuera del rago")
frutas=["manzana","banana","cereza","naranja","uva"]
obtener_elemento(frutas) 