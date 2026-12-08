
import tkinter as tk
from tkinter import messagebox

from logica import (
    OPCIONES,
    generar_opcion_automatica,
    determinar_ganador
)

from marcador import Marcador


class JuegoPiedraPapelTijera:

    def __init__(self, ventana):

        self.ventana = ventana
        self.ventana.title("Piedra, Papel o Tijera")
        self.ventana.geometry("600x550")
        self.ventana.resizable(False, False)

        self.marcador = Marcador()
        self.modalidad = None
        self.seleccion_jugador1 = None

        self.mostrar_menu()

    def limpiar(self):
        for elemento in self.ventana.winfo_children():
            elemento.destroy()

    def mostrar_menu(self):

        self.limpiar()

        tk.Label(
            self.ventana,
            text="PIEDRA, PAPEL O TIJERA",
            font=("Arial", 22, "bold")
        ).pack(pady=35)

        tk.Label(
            self.ventana,
            text="Selecciona la modalidad de juego",
            font=("Arial", 13)
        ).pack(pady=15)

        tk.Button(
            self.ventana,
            text="Jugador contra Jugador",
            width=25,
            command=lambda: self.iniciar("dos_jugadores")
        ).pack(pady=10)

        tk.Button(
            self.ventana,
            text="Jugador contra Computadora",
            width=25,
            command=lambda: self.iniciar("computadora")
        ).pack(pady=10)

        tk.Button(
            self.ventana,
            text="Finalizar juego",
            width=25,
            command=self.finalizar
        ).pack(pady=20)

    def iniciar(self, modalidad):

        self.modalidad = modalidad
        self.seleccion_jugador1 = None
        self.mostrar_juego()

    def mostrar_juego(self):

        self.limpiar()

        titulo = (
            "Jugador contra Jugador"
            if self.modalidad == "dos_jugadores"
            else "Jugador contra Computadora"
        )

        tk.Label(
            self.ventana,
            text=titulo,
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        self.resultado_label = tk.Label(
            self.ventana,
            text="Selecciona tu jugada",
            font=("Arial", 13)
        )
        self.resultado_label.pack(pady=15)

        for opcion in OPCIONES:

            tk.Button(
                self.ventana,
                text=opcion,
                width=18,
                command=lambda op=opcion: self.seleccionar(op)
            ).pack(pady=5)

        self.marcador_label = tk.Label(
            self.ventana,
            text="",
            font=("Arial", 13, "bold")
        )
        self.marcador_label.pack(pady=20)

        self.actualizar_marcador()

        tk.Button(
            self.ventana,
            text="Reiniciar partida",
            command=self.reiniciar
        ).pack(pady=5)

        tk.Button(
            self.ventana,
            text="Volver al menú",
            command=self.mostrar_menu
        ).pack(pady=5)

        tk.Button(
            self.ventana,
            text="Finalizar juego",
            command=self.finalizar
        ).pack(pady=5)

    def seleccionar(self, opcion):

        if self.modalidad == "computadora":

            opcion_computadora = generar_opcion_automatica()

            self.procesar_resultado(
                opcion,
                opcion_computadora
            )

        else:

            if self.seleccion_jugador1 is None:

                self.seleccion_jugador1 = opcion

                self.resultado_label.config(
                    text="Jugador 1 eligió. Ahora juega el Jugador 2."
                )

            else:

                opcion_jugador2 = opcion

                self.procesar_resultado(
                    self.seleccion_jugador1,
                    opcion_jugador2
                )

                self.seleccion_jugador1 = None

    def procesar_resultado(self, opcion1, opcion2):

        resultado = determinar_ganador(opcion1, opcion2)

        if resultado == "Seleccion invalida":
            self.resultado_label.config(text=resultado)
            return

        if self.modalidad == "computadora":
            nombre1 = "Jugador"
            nombre2 = "Computadora"
        else:
            nombre1 = "Jugador 1"
            nombre2 = "Jugador 2"

        if resultado == "Jugador 1":
            mensaje = f"¡Gana {nombre1}!"
        elif resultado == "Jugador 2":
            mensaje = f"¡Gana {nombre2}!"
        else:
            mensaje = "¡Es un empate!"

        self.resultado_label.config(
            text=(
                f"{nombre1}: {opcion1}\n"
                f"{nombre2}: {opcion2}\n\n"
                f"{mensaje}"
            )
        )

        if resultado != "Empate":
            if self.modalidad == "computadora":
                resultado_marcador = (
                    "Jugador 1" if resultado == "Jugador 1"
                    else "Jugador 2"
                )
            else:
                resultado_marcador = resultado

            self.marcador.actualizar(resultado_marcador)

        self.actualizar_marcador()

    def actualizar_marcador(self):

        puntos1, puntos2 = self.marcador.consultar()

        self.marcador_label.config(
            text=f"Marcador: {puntos1} - {puntos2}"
        )

    def reiniciar(self):

        self.marcador.reiniciar()
        self.seleccion_jugador1 = None
        self.mostrar_juego()

    def finalizar(self):

        messagebox.showinfo(
            "Fin del juego",
            "Gracias por jugar Piedra, Papel o Tijera."
        )

        self.ventana.destroy()
