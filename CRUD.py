#un crud es la base de cualquier sistema computacional
#son las rutinas de Create (insertar) Read (leer o buscar)
#Update(modificar/actualizar) Delete (Eliminar)
#son la base para cualquier programa como un punto de venta (POS Point
#Of Sale) Clientes, Productos, Ventas, etc

#pip install mysql.connector
import os #funciones del sistema operativo
import time #para el tiempo de ejecución del programa
import mysql.connector #para conectar a la base de datos

#crearemos el módulo que conectará python con la base de datos de 
#mysql
mybd=mysql.connector.connect(
    host='localhost',
    user='root',
    password='1234',
    database='tienda'#nombre de la base de datos
)
#crearemos un cursor (es un objeto que permite manipular una tabla de una 
#base de datos)
mycursor=mybd.cursor()
#crearemos un menú que verá el usuario, (nuestro pequeño front end)
bucle=True
while True:#como está en un while True, se ejecutará al menos 1 vez
    print('---MENU DEL SISTEMA---'
          '\n1. Insertar un producto'
          '\n2. Eliminar un producto'
          '\n3. Buscar un producto'
          '\n4. Modificar un producto'
          '\n5. Mostrar catálogo de productos'
          '\n6. Salir del sistema')
    opcion=int(input('Elige una opción del menu: '))
    #si el usuario elige la opción 1
    if opcion==1:#Create (el usuario quiere guardar un producto CREATE)
        clave=int(input('Clave del producto: '))
        nombre=input('Nombre del producto: ')
        precio=float(input('Precio del producto: '))
        #creamos la instrucción SQL para insertar
        sql='INSERT INTO productos (clave, nombre, precio) VALUES(%s,%s,%s)'
        #creamos la tupla con los datos que se van a insertar
        val=(clave,nombre,precio)
        #preparamos para insertar
        mycursor.execute(sql,val)
        #insertamos
        mybd.commit()
        #avisamos al usuario
        print('Producto agregado al sistema...')
        time.sleep(2)
        os.system('cls')#si estas en linux o mac pones clear (limpiamos la pantalla)
    elif opcion==2:#Eliminar un producto (Delete)
        clave=(input('Ingresa la clave del producto a eliminar: '))
        #Creamos la instrucción sql para eliminar
        sql='DELETE FROM productos WHERE clave=%s'
        #crear la tupla
        val=(clave,)
        #creamos la instrucción para eliminar
        mycursor.execute(sql,val)
        #realizamos la eliminación
        mybd.commit()
        #avisamos al usuario que ya eliminamos el producto
        print(mycursor.rowcount,'Productos eliminados')
        time.sleep(2)
        os.system('cls')
    elif opcion==3:#Buscar un producto (Read)
        clave=input('Escribe el id del producto a buscar: ')
        #Crearemos la consulta en este caso de selección
        sql='SELECT * FROM productos WHERE clave=%s'
        #creamos la tupla
        val=(clave,)
        #preparamos la instrucción
        mycursor.execute(sql,val)
        #verificamos si existe el producto
        myresult=mycursor.fetchall() #--> myresult[0]
        if myresult:#si en myresult hay datos???
            producto=myresult[0] #accedemos primero a la tupla para poder llamar despues los campos que necesitemos, en este caso quize mostrar el nombre del producto y su precio correspondiente
            #aunque tambien se puede simplemente usar myresult{0} que accede a todos los campos y los imprime pero tal cual lo vemos en la base de datos
            print(f'El producto sí existe. Nombre del artículo: {producto[1]}, con un precio de: {producto[2]}')
            #print(f'El producto sí existe. Nombre del artículo: {myresult[0]}')
        else:#si no hay resultados
            print('El producto no existe en el sistema...')
        time.sleep(5)
        os.system('cls')
    elif opcion==4:#modificar un producto (Update)
        clave=input('Clave del producto a modificar: ')
        nombre=input('Nuevo nombre del producto: ')
        precio=float(input('Nuevo precio del producto: '))
        #Crearemos una consulta de actualización
        sql='UPDATE productos SET nombre=%s,precio=%s WHERE clave=%s'
        #crearemos la tupla con los nuevos datos
        val=(nombre,precio,clave)
        #preparamos para la ejecución   
        mycursor.execute(sql,val)
        #se realiza la modificación
        mybd.commit()
        #le avisamos al usuario
        print('El producto se ha modificado correctamente')
        time.sleep(2)
        os.system('cls')
    elif opcion==5:#Consulta General (Read)
        #crearemos una consulta general a la tabla productos
        mycursor.execute('SELECT * FROM productos')
        myresult=mycursor.fetchall()
        #mostramos el contenido de la tabla
        print('---CATALOGO DE PRODUCTOS---')
        for x in myresult:
            #imprimimos cada fila o registro de la tabla
            print(x)
        #time.sleep(4)
        input('Presiona enter para continuar...')
        os.system('cls')
    elif opcion==6:#salir del sistema
        respuesta=input('Estas seguro? (s/n): ')
        if respuesta.upper()=='S':
            mensaje = 'Saliendo del sistema... Que tengas un buen resto de día'
            for x in mensaje:
                print(x, end='', flush=True)
                time.sleep(0.1)
            os.system('cls')
            break
    else:#si la opción no fue un numero del 1 al 6
        print('Opción no válida, intenta de nuevo...')
        time.sleep(2)
mybd.close()
exit()
        
        
        
        
        
        
        









