
# =====================================================
# PROYECTO: PIEDRA, PAPEL O TIJERA
# ARCHIVO: interfaz.py
# DESCRIPCION: Interfaz grafica del sistema
# =====================================================

# Importacion de librerias para crear la interfaz grafica.
import tkinter as tk
from tkinter import messagebox

# Importacion de funciones del modulo de logica.
from logica import (
    OPCIONES,
    generar_opcion_automatica,
    determinar_ganador
)

# Importacion de la clase encargada de administrar el marcador.
from marcador import Marcador


# =====================================================
# CLASE PRINCIPAL DEL JUEGO
# =====================================================

class JuegoPiedraPapelTijera:

    # -------------------------------------------------
    # CONSTRUCTOR: Inicializa la ventana y los atributos.
    # -------------------------------------------------

    def __init__(self, ventana):

        # Configuracion de la ventana principal.
        self.ventana = ventana
        self.ventana.title("Piedra, Papel o Tijera")
        self.ventana.geometry("600x550")
        self.ventana.resizable(False, False)

        # Inicializacion de las variables del juego.
        self.marcador = Marcador()
        self.modalidad = None
        self.seleccion_jugador1 = None

        # Mostrar el menu principal al iniciar el programa.
        self.mostrar_menu()

    # =================================================
    # LIMPIAR LA VENTANA
    # =================================================

    def limpiar(self):

        # Se utiliza un bucle FOR para recorrer todos
        # los elementos existentes en la ventana y eliminarlos.
        for elemento in self.ventana.winfo_children():
            elemento.destroy()

    # =================================================
    # MOSTRAR MENU PRINCIPAL
    # =================================================

    def mostrar_menu(self):

        # Eliminar los elementos de la pantalla anterior.
        self.limpiar()

        # Titulo principal del juego.
        tk.Label(
            self.ventana,
            text="PIEDRA, PAPEL O TIJERA",
            font=("Arial", 22, "bold")
        ).pack(pady=35)

        # Instrucciones para seleccionar la modalidad.
        tk.Label(
            self.ventana,
            text="Selecciona la modalidad de juego",
            font=("Arial", 13)
        ).pack(pady=15)

        # Boton para jugar entre dos participantes.
        tk.Button(
            self.ventana,
            text="Jugador contra Jugador",
            width=25,
            command=lambda: self.iniciar("dos_jugadores")
        ).pack(pady=10)

        # Boton para jugar contra la computadora.
        tk.Button(
            self.ventana,
            text="Jugador contra Computadora",
            width=25,
            command=lambda: self.iniciar("computadora")
        ).pack(pady=10)

        # Boton para finalizar la aplicacion.
        tk.Button(
            self.ventana,
            text="Finalizar juego",
            width=25,
            command=self.finalizar
        ).pack(pady=20)

    # =================================================
    # INICIAR PARTIDA
    # =================================================

    def iniciar(self, modalidad):

        # Guardar la modalidad seleccionada por el usuario.
        self.modalidad = modalidad

        # Limpiar la seleccion pendiente del jugador 1.
        self.seleccion_jugador1 = None

        # Restablecer el marcador al iniciar una partida.
        self.marcador.reiniciar()

        # Mostrar la pantalla principal del juego.
        self.mostrar_juego()

    # =================================================
    # MOSTRAR INTERFAZ DEL JUEGO
    # =================================================

    def mostrar_juego(self):

        # Limpiar los componentes de la ventana.
        self.limpiar()

        # Determinar el titulo segun la modalidad elegida.
        if self.modalidad == "dos_jugadores":

            titulo = "Jugador contra Jugador"

        else:

            titulo = "Jugador contra Computadora"

        # Mostrar el titulo de la modalidad.
        tk.Label(
            self.ventana,
            text=titulo,
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # Mostrar las instrucciones para seleccionar una jugada.
        self.resultado_label = tk.Label(
            self.ventana,
            text="Selecciona tu jugada",
            font=("Arial", 13)
        )
        self.resultado_label.pack(pady=15)

        # Crear los botones de las opciones disponibles.
        # El bucle FOR evita escribir un boton por separado.
        for opcion in OPCIONES:

            tk.Button(
                self.ventana,
                text=opcion,
                width=18,
                command=lambda op=opcion: self.seleccionar(op)
            ).pack(pady=5)

        # Crear el espacio donde se visualizaran los puntos.
        self.marcador_label = tk.Label(
            self.ventana,
            text="",
            font=("Arial", 13, "bold")
        )
        self.marcador_label.pack(pady=20)

        # Mostrar las puntuaciones actuales.
        self.actualizar_marcador()

        # Boton para reiniciar la partida.
        tk.Button(
            self.ventana,
            text="Reiniciar partida",
            command=self.reiniciar
        ).pack(pady=5)

        # Boton para regresar al menu principal.
        tk.Button(
            self.ventana,
            text="Volver al menú",
            command=self.mostrar_menu
        ).pack(pady=5)

        # Boton para cerrar el programa.
        tk.Button(
            self.ventana,
            text="Finalizar juego",
            command=self.finalizar
        ).pack(pady=5)

    # =================================================
    # SELECCIONAR OPCION
    # =================================================

    def seleccionar(self, opcion):

        # Validar que la opcion seleccionada sea correcta.
        if opcion not in OPCIONES:

            messagebox.showerror(
                "Error",
                "La seleccion no es valida."
            )

            return

        # ---------------------------------------------
        # MODALIDAD JUGADOR CONTRA COMPUTADORA
        # ---------------------------------------------

        if self.modalidad == "computadora":

            # La computadora genera una opcion aleatoria.
            opcion_computadora = generar_opcion_automatica()

            # Enviar ambas elecciones para determinar el resultado.
            self.procesar_resultado(
                opcion,
                opcion_computadora
            )

        # ---------------------------------------------
        # MODALIDAD JUGADOR CONTRA JUGADOR
        # ---------------------------------------------

        else:

            # Verificar si el primer jugador ya selecciono.
            if self.seleccion_jugador1 is None:

                # Guardar la eleccion del primer participante.
                self.seleccion_jugador1 = opcion

                # Solicitar la seleccion del segundo jugador.
                self.resultado_label.config(
                    text="Jugador 1 eligió. Ahora juega el Jugador 2."
                )

            else:

                # Guardar la eleccion del segundo participante.
                opcion_jugador2 = opcion

                # Comparar las elecciones de ambos jugadores.
                self.procesar_resultado(
                    self.seleccion_jugador1,
                    opcion_jugador2
                )

                # Limpiar la seleccion para permitir otra ronda.
                self.seleccion_jugador1 = None

    # =================================================
    # PROCESAR RESULTADO DE LA PARTIDA
    # =================================================

    def procesar_resultado(self, opcion1, opcion2):

        # Llamar a la funcion que compara las elecciones.
        resultado = determinar_ganador(opcion1, opcion2)

        # Verificar que las elecciones sean validas.
        if resultado == "Seleccion invalida":

            self.resultado_label.config(text=resultado)

            return

        # ---------------------------------------------
        # IDENTIFICAR A LOS PARTICIPANTES
        # ---------------------------------------------

        if self.modalidad == "computadora":

            nombre1 = "Jugador"
            nombre2 = "Computadora"

        else:

            nombre1 = "Jugador 1"
            nombre2 = "Jugador 2"

        # ---------------------------------------------
        # DETERMINAR EL MENSAJE DEL RESULTADO
        # ---------------------------------------------

        if resultado == "Jugador 1":

            mensaje = f"¡Gana {nombre1}!"

        elif resultado == "Jugador 2":

            mensaje = f"¡Gana {nombre2}!"

        else:

            mensaje = "¡Es un empate!"

        # Mostrar las elecciones y el resultado obtenido.
        self.resultado_label.config(
            text=(
                f"{nombre1}: {opcion1}\n"
                f"{nombre2}: {opcion2}\n\n"
                f"{mensaje}"
            )
        )

        # Actualizar el marcador con el resultado obtenido.
        self.marcador.actualizar(resultado)

        # Refrescar la informacion de las puntuaciones.
        self.actualizar_marcador()

    # =================================================
    # ACTUALIZAR MARCADOR
    # =================================================

    def actualizar_marcador(self):

        # Consultar los puntos registrados de los participantes.
        puntos1, puntos2 = self.marcador.consultar()

        # Mostrar las puntuaciones en pantalla.
        self.marcador_label.config(
            text=f"Marcador: {puntos1} - {puntos2}"
        )

    # =================================================
    # REINICIAR PARTIDA
    # =================================================

    def reiniciar(self):

        # Restablecer las puntuaciones de los jugadores.
        self.marcador.reiniciar()

        # Eliminar cualquier eleccion pendiente.
        self.seleccion_jugador1 = None

        # Volver a mostrar la pantalla del juego.
        self.mostrar_juego()

        # Informar al usuario que la partida fue reiniciada.
        messagebox.showinfo(
            "Partida reiniciada",
            "El marcador se ha restablecido."
        )

    # =================================================
    # FINALIZAR JUEGO
    # =================================================

    def finalizar(self):

        # Mostrar un mensaje antes de cerrar el programa.
        messagebox.showinfo(
            "Fin del juego",
            "Gracias por jugar Piedra, Papel o Tijera."
        )

        # Cerrar la ventana principal.
        self.ventana.destroy()
