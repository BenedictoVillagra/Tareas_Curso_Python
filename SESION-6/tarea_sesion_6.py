#Ejercicio de tarea:

# Una empresa necesita determinar el sueldo líquido que 
# debe pagar a sus empleados. El sueldo líquido se determina a partir del
# sueldo bruto menos el 21.5% de descuento en impuestos. Agregar un bono en base a los siguientes rangos de sueldo:
# - inferior a 600 mil el bono es de 20 mil
# - entre 600 y 900 mil el bono es de 25 mil
# - superior a 900 mil el bono es de 30 mil
# Mostrar el sieldo líquido para una cantidad inicialmente desconocida de empleados


cantidad_empleados = int(input("Ingrese la Cantidad de Empleados: "))

contador = 0

for contador in range(0, cantidad_empleados):
    print(f"EMPLEADO {contador + 1}")
    sueldo_bruto = int(input("Ingrese Sueldo Bruto del Empleado : "))
    if sueldo_bruto < 600000:
        sueldo_liquido = sueldo_bruto + 20000
        print(f"El Sueldo con Bono del Empleado {contador +1} es: ${sueldo_liquido}")
        sueldo_liquido = sueldo_liquido * (1-0.215)
        print(f"El Sueldo del Empleado {contador +1} es: ${sueldo_liquido}")
        contador = contador + 1
        
    elif sueldo_bruto >= 600000 and sueldo_bruto < 900000:
        sueldo_liquido = sueldo_bruto + 25000
        print(f"El Sueldo con Bono del Empleado {contador +1} es: ${sueldo_liquido}")
        sueldo_liquido = sueldo_liquido * (1-0.215)
        print(f"El Sueldo del Empleado {contador +1} es: ${sueldo_liquido}")
        contador = contador + 1
        
    else:
        sueldo_liquido = sueldo_bruto + 30000
        print(f"El Sueldo con Bono del Empleado {contador +1} es: ${sueldo_liquido}")
        sueldo_liquido = sueldo_liquido * (1-0.215)
        print(f"El Sueldo del Empleado {contador +1} es: ${sueldo_liquido}")
        contador = contador + 1
