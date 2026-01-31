#La bodega almacena artículos de los que se desea registrar para cada tipo 
#de artículo el código numérico interno, el nombre del artículo, la cantidad de 
#unidades en existencia (stock) y el nombre de la unidad o departamento de 
#la empresa que lo dejó almacenado.
#Considera los siguientes requisitos:
# • Los datos de los artículos deben ser almacenados en una lista de listas o en una lista de diccionarios (sólo para valientes).
# • El programa debe permitir el ingreso y la eliminación de artículos. También debe permitir la búsqueda de un artículo mediante el código interno y la modificación del stock.
# • Las opciones deben presentarse mediante un menú.

separador = ("-------------------------------------")


# producto [código, "nombre", stock, "departamento"]
producto1 = [2525, "Bandeja DH Toyota", 5, "Repuestos"]
producto2 = [2526, "Bandeja LH Toyota", 2, "Repuestos"]
producto3 = [3548, "Aceite Motor 7L", 10, "Lubricantes"]

lista_productos = [producto1, producto2, producto3]


while True:
    print("-----------------MENU----------------")
    print("1 - Agregar Producto")
    print("2 - Quitar Producto")
    print("3 - Buscar Producto")
    print("4 - Modificar Stock")
    print("5 - Terminar")
    
    print(separador)
    
    opcion = int(input("Ingrese su Opción (1, 2, 3, 4 o 5): "))
    
    if opcion == 1:
   
        codigo = int(input("Ingrese Código del nuevo producto: "))
        nombre = input("Ingrese Nombre del nuevo producto: ")
        stock = int(input("Ingrese Stock del nuevo producto: "))
        departamento = input("Ingrese departamento del nuevo producto: ")
        
        lista_productos.append([codigo, nombre, stock, departamento])
        
        print(f"Nuevo Producto Agregado: {[codigo, nombre, stock, departamento]}")
        
    elif opcion == 2:
        codigo_quitar = int(input("Ingrese Código del producto que desea quitar: "))
        
        encontrado = False

        for producto in lista_productos:
            if producto[0] == codigo_quitar:
                lista_productos.remove(producto)
                print("Producto eliminado correctamente")
                encontrado = True
                break

        if not encontrado:
            print("Producto No Encontrado")
                
    elif opcion == 3:
        codigo_busqueda = int(input("Ingrese Código del producto que desea buscar: "))
        
        encontrado = False
        
        for producto in lista_productos:
            if producto[0] == codigo_busqueda:
                print("Producto Encontrado:")
                print(f"Código: {producto[0]}")
                print(f"Nombre: {producto[1]}")
                print(f"Stock: {producto[2]}")
                print(f"Departamento: {producto[3]}")
                encontrado = True
                break

        if not encontrado:
            print("Producto NO Encontrado")
            
    elif opcion == 4:
        codigo_busqueda = int(input("Ingrese Código del producto que desea modificar: "))
        
        encontrado = False
        
        for producto in lista_productos:
            if producto[0] == codigo_busqueda:
                print(producto)
                nuevo_stock = int(input("Ingrese nuevo stock del producto: " ))
                producto[2] = nuevo_stock
                print(f"Producto {codigo_busqueda} Modificado")
                print(producto)
                encontrado = True
                break
                
        if not encontrado:
            print("Producto No Encontrado")
                
    elif opcion == 5:
        print("¡Adios!")
        break
    
    else:
        print("Opción Invalida")