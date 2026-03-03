from figuras.figura import Figura

class Triangulo(Figura):
    
    def __init__(self):
        super().__init__()
        self.base= 0
        self.altura= 0
        self.area2= 0
        
    def leerDatosTriangulo(self):
        self.base = int(input("base:  "))
        self.altura = int(input("altura:  "))
      
        
    def calcular_area_triangulo(self):
        self.area2= (self.base*self.altura) / 2
        
    def mostrarResultadosTriangulo(self):
        print("el area del triangulo es: " ,self.area2)
        print(self.color)