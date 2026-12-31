import numpy as np

class Pila:
    __cantidad: int
    __tope: int
    __arreglo: np.ndarray

    def __init__(self, cantidad):
        self.__cantidad = cantidad
        self.__tope = 0
        self.__arreglo = np.empty(self.__cantidad, dtype=object)

    def vacia(self):
        return self.__tope == 0

    def insertar(self, x):
        if self.__tope < self.__cantidad - 1:
            if self.vacia() or self.__arreglo[self.__tope - 1] > x:
                self.__arreglo[self.__tope] = x
                self.__tope += 1
                return x
            else: 
                print ("No puede apilar una pieza sobre una más pequeña.")
                return None
        else:
            print ("Pila llena.")
            return None

    def suprimir(self):
        if self.vacia():
            print("Pila vacia")
            return None
        else:
            self.__tope -= 1
            elemento=self.__arreglo[self.__tope]
            return elemento

    def mostrar(self):
        if self.vacia():
            print("Pila vacia")
        else:
            for i in range(self.__tope -1, -1, -1):
                print(int(self.__arreglo[i]))

    def cargarHanoi(self,discos):
        while discos != 0:
            self.insertar(discos)
            discos -= 1