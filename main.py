
import tkinter as tk
from interfaz import JuegoPiedraPapelTijera


def main():

    ventana = tk.Tk()

    juego = JuegoPiedraPapelTijera(ventana)

    ventana.mainloop()


if __name__ == "__main__":
    main()
