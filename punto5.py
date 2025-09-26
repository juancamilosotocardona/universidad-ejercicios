def mazo_cartas():
    
    mazo = ['As de Picas', 'Rey de Corazones', '10 de Tréboles', 'Reina de Diamantes']

    ultima = mazo.pop()
    print("La última carta fue:", ultima)

    primera = mazo.pop(0)
    print("La primera carta fue:", primera)

    print("Las cartas que quedaron en el mazo son:", mazo)

mazo_cartas()
