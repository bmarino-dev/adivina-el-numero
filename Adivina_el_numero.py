import tkinter as tk
import random

#funcion que crea un numero random entero
def numero_random():
    numero_random = random.randint(1, 100)
    return numero_random



n = 0   
#funcion que aumenta el numero de intentos
def aumento_intentos():
    global n
    n += 1
    etiqueta_intentos.config(text=f"Intento N: {n}")
    

#funcion que recibe el numero  y devuelve si es el verdadero, si esta mas bajo o si esta mas alto
def numero_recibido():
    global numero
    global n
    try:
        numero_recibido = int(entrada_numero.get())
        if numero_recibido == numero:
            numero = numero_random()
            etiqueta_error.config(text="CORRECTO!")
            n = 0
            etiqueta_intentos.config(text=f"Intento N: {n}")
            entrada_numero.delete(0,tk.END)
                
        elif numero_recibido > numero:
            etiqueta_error.config(text="Mas bajo!")
            aumento_intentos()
            
        else:
            etiqueta_error.config(text="Mas alto!")
            aumento_intentos()
                
    except ValueError:
        entrada_numero.delete(0,tk.END)
        entrada_numero.insert(0,"Error!")








#Ventana Principal
ventana = tk.Tk()
ventana.title("Adivina el numero")
ventana.geometry("400x250")
ventana.resizable("false","false")


#Etiqueta coloque aqui su numero:
etiqueta_coloque = tk.Label(ventana, text="Coloque aqui el numero:", font=("Arial",18), bg="light blue")
etiqueta_coloque.pack(fill="x")


#entrada del numero
entrada_numero = tk.Entry(ventana,font=("Arial",14))
entrada_numero.pack(pady=10)



#boton que envia el numero de la entrada
boton = tk.Button(ventana, font=("Arial",15), text="Enviar", command=numero_recibido)
boton.pack()

#guardado de numero random
numero = numero_random()

n = 0
#label con los intentos
etiqueta_intentos = tk.Label(text=f"Intento N: {n}", font=("Arial",18))
etiqueta_intentos.place(x=138, y=180)

#label que dice si es correcto o si es mas alto o mas bajo
etiqueta_error = tk.Label(text="", font=("Arial",16))
etiqueta_error.place(x=150, y=220)


ventana.mainloop()