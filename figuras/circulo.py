import math
from figuras.figura import Figura

class Circulo(Figura):
    

    def __init__(self):
        super().__init__()
        self.radio= 0
        self.area=0
        
    def leerDatosCirculo(self):
        self.radio = int(input("radio:  "))
        
    def calcular_Area_Circulo(self):
        self.area= math.pi*self.radio**2
        
    def mostrarResultadosCirculo(self):
        print("el area es : ", self.area)
        print(self.color)