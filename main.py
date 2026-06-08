codigo = []
nombre_del_producto = []
precio = []
cantidad_de_stock = []


def cargar_productos():
    solicitar_codigo = int(input("Ingrese el codigo del producto: "))

    while solicitar_codigo <= 0:
            solicitar_codigo= int(input("Error, reingrese el codigo del producto: "))

    repetido = False

    for i in range(len(codigo)):
        if codigo[i] == solicitar_codigo:
            repetido = True

    while repetido == True:
        solicitar_codigo = int(input("Error, el codigo ya existe. Reingrese: "))
        repetido = False

        for i in range(len(codigo)):
            if codigo[i] == solicitar_codigo:
                repetido = True

    codigo.append(solicitar_codigo)

    producto = input("Ingrese el nombre del producto: ")
    while producto == "":
        producto = input("Error, reingrese el nombre del producto: ")    
    
    nombre_del_producto.append(producto)

    solicitar_precio = float(input("Ingrese el precio del producto: "))

    while solicitar_precio <= 0:
        solicitar_precio = float(input("Error, reingrese el precio: "))

    precio.append(solicitar_precio)

    stock = int(input("Ingrese el stock disponible del producto: "))
    while stock < 0:
        stock = int(input("Error, reingrese la cantidad de stock: "))

    cantidad_de_stock.append(stock)


def mostrar_productos():
    if len(codigo) == 0:
        print("No hay productos cargados")
    for i in range(len(codigo)):
        print(f"Producto: {nombre_del_producto[i]}\nCodigo: {codigo[i]}\nPrecio: {precio[i]}\nStock: {cantidad_de_stock[i]}")


def buscar_productos():
    codigo_buscado = int(input("Ingrese el codigo del producto que desea buscar: "))
    encontrado = False
    for i in range(len(codigo)):
        if codigo_buscado == codigo[i]:
            print(f"El codigo del producto buscado es: {codigo[i]}\nProducto: {nombre_del_producto[i]}\nPrecio: {precio[i]}\nStock: {cantidad_de_stock[i]}")
            encontrado = True

    if encontrado == False:
        print("Error, producto no encontrado")


def ordenar_productos():
    if len(codigo) == 0:
        print("No hay productos cargados")
    else:
        for j in range(len(codigo)):
            for i in range(len(codigo)- 1):
                if precio[i] > precio[i + 1]:
                    temp_precio = precio[i]
                    precio[i] = precio[i + 1]
                    precio[i + 1] = temp_precio

                    temp_codigo = codigo[i]
                    codigo[i] = codigo[i + 1]
                    codigo[i + 1] = temp_codigo

                    temp_producto = nombre_del_producto[i]
                    nombre_del_producto[i] = nombre_del_producto[i + 1]
                    nombre_del_producto[i + 1] = temp_producto

                    temp_stock = cantidad_de_stock[i]
                    cantidad_de_stock[i] = cantidad_de_stock[i + 1]
                    cantidad_de_stock[i + 1] = temp_stock
        
    
            
        print("Productos ordenados correctamente")

def mostrar_menor_stock():
    if len(codigo) == 0:
        print("No hay productos cargados")
    else:
        len(codigo) > 0
        min_stock = cantidad_de_stock[0]
        posicion = 0
        for i in range(len(codigo)):
          if cantidad_de_stock[i] < min_stock:
               min_stock = cantidad_de_stock[i]
               posicion = i     
        print(f"El producto con menor stock es: {nombre_del_producto[posicion]}")
        print(f"Cantidad de stock: {cantidad_de_stock[posicion]}")
     

def valor_total():
    if len(codigo) == 0:
        print("No hay productos cargados")
    else:
        total = 0
        for i in range(len(codigo)):
            total += precio[i] * cantidad_de_stock[i]
        print(f"El valor total del inventario es: {total}")


opcion = 0

while opcion != 7:
    print("==========================\nSUPERMERCADO PYTHON MARKET\n==========================")

    print("1. Cargar producto:\n2. Mostrar productos:\n3. Buscar producto por código:\n4. Ordenar productos por precio:\n5. Mostrar producto con menor stock:\n6. Calcular valor total del inventario:\n7. Salir")

    opcion = int(input("Ingrese una opcion: "))

    while opcion < 1 or opcion > 7:
        opcion = int(input("Error, reingrese una opcion: "))

    match opcion:
        case 1:
            cargar_productos()
        case 2:
            mostrar_productos()
        case 3:
            buscar_productos()
        case 4:
            ordenar_productos()
        case 5:
            mostrar_menor_stock()
        case 6:
            valor_total()
        case 7:
            break
        





