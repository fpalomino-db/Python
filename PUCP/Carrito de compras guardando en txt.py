#EJEMPLO DE CARRITO DE COMPRAS
import os
import time as t

archivo_carrito = "carrito_compras.txt"
carrito=[]

try:
    with open(archivo_carrito, "r") as archivo:
        lineas = archivo.readlines()
        for linea in lineas:
            linea.strip()
            if linea.startswith("- "):
                producto = linea[2:]
                carrito.append(producto)

        print("carrito cargado con los datos del archivo")
except FileNotFoundError:
    print(" --> No existe el archivo, se iniciara el carrito vacio... <--")

#MENU PRINCIPAL
print("\n CARRITO DE COMPRAS")
print("OPCIONES: ")
print("1 .- Agregar productos")
print("2 .- Quitar productos")
print("3 .- Mostrar productos")
print("4 .- Salir y guardar")
print("=============\n")

while True:
    opcion = input("Ingrese una opcion del 1 al 4: ")
    if opcion == "1":
        producto= input("Ingresa el nombre del producto: a agregar: ")
        carrito.append(producto)
        print(f"--> {producto} agregado al carrito")
        t.sleep(1)
        os.system('cls')
        pass
    elif opcion == "2":
        producto= input("Ingresa el nombre del producto: a quitar: ")
        if producto in carrito:
          carrito.remove(producto)
          print(f"--> {producto} eliminado del carrito")
        else:
          print(f"--> {producto} no se encuentra en el carrito")
          pass
    elif opcion == "3":
        print("\n =======CARRITO ACTUAL: ")
        if len(carrito) == 0:
            print("El carrito esta vacio")
        else:
            for item in carrito:
                print(f"--> {item}")
        pass
    elif opcion == "4":
        with open(archivo_carrito, "w") as archivo:
            if len(carrito)==0:
                archivo.write("El carrito esta vacio")
            else:
                for item in carrito:
                    archivo.write(f"{item}\n")
    elif opcion == "5":
        productoEditar= input("Ingresa el nombre del producto: a editar: ")
        if productoEditar in carrito:
            indice= carrito.index(productoEditar)
            nuevoProducto= input("Ingresa el nuevo nombre del producto: ")
            carrito[indice]= nuevoProducto
            print(f"Producto modificado de {productoEditar} a {nuevoProducto}")
            os.system('cls')
        else:
            print(f"--> {productoEditar} no se encuentra en el carrito")
    else:
        print("Opcion no valida")
        t.sleep(1)
        os.system('cls')
exit()