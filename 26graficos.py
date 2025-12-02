#Creamos otro programa con interfaz con la libreria tkinter
import tkinter as tk
#importamos la clase messagebox
from tkinter import messagebox
#creamos la funcion que manejara los cuadros de dialogo y las etiquetas
def etiquetas_y_texto():
    #creamos la ventana
    ventana=tk.Tk()#la segunda T es la unica mayuscula
    ventana.title("Etiquetas y cuadros de texto")
    #el metodo geometry ajusta el tamaño de la ventana
    ventana.geometry("400x250")
    #crearemos una etiqueta personalizada con un objeto Label
    etiqueta=tk.Label(ventana, text="Ingresa tu nombre: ", font=("Arial",12,"bold"),fg="blue")
    #metemos el componente dentro de la ventana
    etiqueta.pack(pady=5)#con una separacion eje Y de 5 pixeles
    #crearemos un cuadro de texto personalizado
    entrada=tk.Entry(ventana, font=("Arial",12),width=30,justify="right")
    #metemos el componente Entry dentro de la ventana
    entrada.pack(pady=8)
    #crearemos otra funcion para mostrar el nombre introducido
    def mostrar_nombre():
        #obtenemos los datos que hay en la entrada(get) y eliminamos los espacios (strip)
        nombre=entrada.get().strip()
        if nombre: #si hay informacion en la variable nombre entonces:
            messagebox.showinfo("Nombre:",f" Tu nombre es: {nombre}")
        else:# si no hay informacion
            messagebox.showwarning("Advertencia","Por favor ingresa un nombre")
    #Crearemos un frame para agrupar y centrar varios botones
    marco_botones=tk.Frame(ventana)# metemos un marco dentro de la ventana
    marco_botones.pack(pady=10, expand=True)#acomoda los botones 10 pixeles abajo del anterior componente

    #boton para mostrar el nombre
    boton_mostrar=tk.Button(marco_botones, text= "Mostrar", font=("Arial", 12), bg="green",fg="purple",width=10, command=mostrar_nombre)
    boton_mostrar.pack(side=tk.LEFT, padx= 10)
    ventana.mainloop()
#invocaremos la funcion
etiquetas_y_texto()
