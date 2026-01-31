
def area_triangulo(b, h):
    A = b * h/2
    print(f"El Área del Triángulo es: {A}")

def area_circulo(r):
    A = 3.14 * r**2
    print(f"El Área del Circulo es: {A}")    
      

print("----------------------------CALCULADORA DE AREAS----------------------------------")

while True:
    print("1 - Calcular Área de un Triangulo")
    print("2 - Calcular Área de un Circulo")
    print("3 - Salir")
    print("----------------------------------------------------------------------------------")
    opcion = int(input("Ingrese su Opción (1, 2, 3): "))
    
    if opcion == 1:
        base = float(input("Ingrese la medida de la Base del triangulo: "))
        altura = float(input("Ingrese la medida de la Altura del triangulo: "))
        area_triangulo(base, altura)
        
    elif opcion == 2:
        radio = float(input("Ingrese la medida del Radio del Circulo: "))
        area_circulo(radio)
    elif opcion == 3:
        print("¡Adios!")
        break
    else:
        print("Opción Invalida")
        
    print("----------------------------CALCULADORA DE AREAS----------------------------------")
    