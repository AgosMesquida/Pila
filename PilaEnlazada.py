from nodo import Celda

class Pila:
    __cant: int
    __tope: Celda

    def __init__ (self, xTope= None, xCant=0):
        self.__cant=xCant
        self.__tope=xTope

    def vacia (self):
        return self.__cant == 0
    
    def insertar (self, unItem):
        unaCelda = Celda (unItem, self.__tope)
        unaCelda.cargarItem(unItem)
        unaCelda.cargarSig(self.__tope)
        self.__tope=unaCelda
        self.__cant+=1
        return unaCelda.getItem()
    
    def suprimir (self):
        if self.vacia():
            print ("La pila esta vacía")
            return None
        else: 
            unItem=self.__tope.getItem()
            self.__tope=self.__tope.getSig()
            self.__cant-=1
            return unItem
        
    def muestraTope(self):
        return self.__tope.getItem()
    
    def recuperaTope(self):
        return self.__tope
    
    def recorrer(self,aux):
        if aux != None :
            print ("??")