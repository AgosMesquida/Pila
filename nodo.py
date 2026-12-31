class Celda:
    __item: int
    __sig: None

    def __init__ (self, item=None, sig=None):
        self.__item=item
        self.__sig=sig

    def cargarItem (self, unItem):
        self.__item=unItem
    def cargarSig (self,sig):
        self.__sig=sig

    def getItem(self):
        return self.__item
    def getSig(self):
        return self.__sig