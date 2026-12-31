from PilaSecuencial import Pila

def juego(Pila1,Pila2,Pila3,d):
    jugadas=0
    origen=int(input("Indique la pila origen de la que tomará la pieza: "))
    while origen!=4:
        destino=int(input("Ingrese la pila destino a la que quiere realizar el movimiento: "))
        if origen == 1:
            x= Pila1.suprimir()
        elif origen == 2:
            x= Pila2.suprimir()
        elif origen == 3:
            x= Pila3.suprimir()
        if x == None:
            print("Ingrese nuevamete.")
        else:
            if destino == 1:
                if Pila1.insertar(x) is None:
                    if origen == 1:
                        Pila1.insertar(x)
                    elif origen == 2:
                        Pila2.insertar(x)
                    elif origen == 3:
                        Pila3.insertar(x)
                else:
                     Pila1.insertar(x)
            elif destino == 2:
                if Pila2.insertar(x) is None:
                    if origen == 1: 
                        Pila1.insertar(x)
                    elif origen == 2:
                        Pila2.insertar(x)
                    elif origen == 3:
                        Pila3.insertar(x)
                else:
                     Pila2.insertar(x)
            elif destino == 3:
                if Pila3.insertar(x) is None:
                    if origen == 1: 
                        Pila1.insertar(x)
                    elif origen == 2:
                        Pila2.insertar(x)
                    elif origen == 3:
                        Pila3.insertar(x)
                else:
                     Pila3.insertar(x)
            jugadas += 1
        print ("Estado actual:")
        print("Pila 1:")
        Pila1.mostrar()
        print("Pila 2:")
        Pila2.mostrar()
        print("Pila 3:")
        Pila3.mostrar()

        if Pila1.vacia() and Pila2.vacia():
            print ("Se terminó el juego, felicidades!")
            print (f"Cantidad de jugadas realizadas: {jugadas}")
            min=(2**d)-1
            print(f"Catidad mínima de jugadas para ganar: {min}")
            origen = 4
        else:     
            origen=int(input("Indique la pila origen de la que tomará la pieza: "))


if __name__=="__main__":

    print("""-------------------REGLAS-------------------
          1- Solo puede moverse una pieza a la vez
          2- Para tomar la siguiente pieza debe colocarse la anterior en alguna torre.
          3- Solo puede apilar una pieza sobre una más grande.""")
    
    discos= int (input ("Igrese la cantidad de discos con los que desea jugar: "))

    Pila1=Pila(discos+1)
    Pila2=Pila(discos+1)
    Pila3=Pila(discos+1)

    Pila1.cargarHanoi(discos)

    print("Estado inicial:")
    print("Pila 1:")
    Pila1.mostrar()
    print("Pila 2:")
    Pila2.mostrar()
    print("Pila 3:")
    Pila3.mostrar()

    juego(Pila1,Pila2,Pila3,discos)

    print ("Gracias por jugar.")