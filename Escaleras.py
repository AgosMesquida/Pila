from PilaEnlazada import Pila

class Escaleras:
    
    def __init__(self, n=0):
        self.subir(n)
    
    def subir(self, n):
        if n == 0:
            print("No hay escalones")
            return
        pila = Pila(64)
        pila.insertar((n, ""))
        print(f"Formas de subir {n} escalones:")
        while not pila.vacia():
            
            escalon, camino = pila.suprimir() #Extrae los elementos
            
            if escalon == 0:
                print(f"{camino}")

            else:
                if escalon >= 2:
                    pila.insertar((escalon - 2, camino + " 2"))
                
                if escalon >= 1:
                    pila.insertar((escalon - 1, camino + " 1"))
        
if __name__ == '__main__' :
    num = int(input("Ingrese número de peldaños de escalera: "))
    escalera = Escaleras(num)