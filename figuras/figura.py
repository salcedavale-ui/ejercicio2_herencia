
class Figura(object):


    def __init__(self):
            self.nombre= ""
            self.color= ""
    def leerDatosFigura(self):
            self.nombre = input("nombre: ")
            self.color = input("color: ")
    def mostrarResultadosFigura(self):
            print(self.nombre,self.color)