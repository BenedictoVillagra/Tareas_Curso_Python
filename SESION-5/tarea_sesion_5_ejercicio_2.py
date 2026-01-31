# Ejercicio 1
# Escriba un programa con Python que permita el ingreso de 3 notas, de un estudiante y determine el promedio final (media)
# Si el promedio es > o igual a 4 que muestre el mensaje "Aprobado!" en caso contrario "Reprobado!"

# Ejercicio 2
# Modifique el programa anterior de manera que se muestre el mensaje "Va a Exámen" si el promedio se encuentra entre 4.0 y 5.0

# Ejercicio 2

nota1 = float(input("Ingrese Nota 1: "))
nota2 = float(input("Ingrese Nota 2: "))
nota3 = float(input("Ingrese Nota 3: "))

promedio = (nota1 + nota2 + nota3)/3

if promedio < 4:
    print(f"Su promedio es {promedio:.1f} su condición es REPROBADO")
elif promedio >= 4 and promedio < 5:
    print(f"Su promedio es {promedio:.1f} debe rendir EXAMEN")
else:
    print(f"Su promedio es {promedio:.1f} su condición es APROBADO")