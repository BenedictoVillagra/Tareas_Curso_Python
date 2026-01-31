# Ejercicio de Tarea

# Determina el promedio de las N notas de un estudiante. Las notas deben almacenarse en una lista y el programa debe soportar las 
# operaciones: agregar nota, quitar nota, mostrar nota y mostrar promedio

lista_notas = []
separador = ("-------------------------------------")

while True:
    print("-----------------MENU----------------")
    print("1 - Agregar Nota")
    print("2 - Quitar Nota")
    print("3 - Mostrar Notas")
    print("4 - Mostrar Promedio")
    print("5 - Terminar")
    print(separador)
    
    opcion = float(input("Ingrese su Opción (1, 2, 3, 4 o 5): "))

    if opcion == 1:
        print(separador)
        print(f"Sus notas actuales son: {lista_notas}")
        print(separador)
        nota = float(input("Ingrese la Nota que Desea Agregar: "))
        print(separador)
        if nota <= 7:
            lista_notas.append(nota)
        else:
            print(f"Nota NO Valida")
            print(separador)
        print(f"Sus notas actualizadas son: {lista_notas}")
        print(separador)
        
    elif opcion == 2:
        print(separador)
        print(f"Sus notas actuales son: {lista_notas}")
        print(separador)
        nota = float(input("Ingrese la Nota que Desea Quitar: "))
        lista_notas.remove(nota)
        print(separador)
        print(f"Sus notas actualizadas son: {lista_notas}")
        print(separador)
        
    elif opcion == 3:
        print(separador)
        print(f"Sus notas actuales son: {lista_notas}")
        print(separador)
        
    elif opcion == 4: 
        print(separador)
        print(f"Sus notas actuales son: {lista_notas}")
        print(separador)
        suma = 0
        for nota in lista_notas:
            suma = suma + nota
        promedio = suma / len(lista_notas)
        print(f"Su Promedio de Notas es: {promedio:.1f}")
        print(separador) 
        
    elif opcion == 5:
        print(separador)
        print("¡Adios!")
        print(separador)
        break
    else:
        print(separador)
        print("Opción Invalida")
        print(separador)





