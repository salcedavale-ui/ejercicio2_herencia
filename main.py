from figuras.figura import Figura
from figuras.circulo import Circulo
from figuras.triangulo import Triangulo
def main():
  
    
    print("****************")
    
    cir= Circulo()
    cir.leerDatosFigura()
    cir.mostrarResultadosFigura()
    cir.leerDatosCirculo()
    cir.calcular_Area_Circulo()
    cir.mostrarResultadosCirculo()
    
    print("****************")
    
    tri= Triangulo()
    tri.leerDatosFigura()
    tri.mostrarResultadosFigura()
    tri.leerDatosTriangulo()
    tri.calcular_area_triangulo()
    tri.mostrarResultadosTriangulo()
    
  
    
if __name__ == "__main__":
    main()