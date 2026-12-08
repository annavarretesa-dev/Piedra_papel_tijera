
# =====================================================
# PROYECTO: PIEDRA, PAPEL O TIJERA
# ARCHIVO: main.py
# DESCRIPCION: Archivo principal encargado de iniciar
#              la aplicacion y mostrar la ventana.
# =====================================================

# Importar la biblioteca Tkinter para crear la interfaz grafica.
import tkinter as tk

# Importar la clase principal que controla el juego.
from interfaz import JuegoPiedraPapelTijera


# Funcion principal para ejecutar la aplicacion.
def main():

    # Crear la ventana principal de la aplicacion.
    ventana = tk.Tk()

    # Crear una instancia del juego y asociarla a la ventana.
    juego = JuegoPiedraPapelTijera(ventana)

    # Mantener la ventana abierta y esperar las acciones del usuario.
    ventana.mainloop()


# Verificar que este archivo se ejecute directamente.
if __name__ == "__main__":

    # Ejecutar la funcion principal del programa.
    main()
