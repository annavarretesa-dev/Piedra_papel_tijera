
# =====================================================
# PROYECTO: PIEDRA, PAPEL O TIJERA
# ARCHIVO: marcador.py
# DESCRIPCION: Administra y consulta los puntos
#              obtenidos por los jugadores.
# =====================================================

class Marcador:

    # Inicializar el marcador con cero puntos para cada jugador.
    def __init__(self):
        self.puntos_jugador1 = 0
        self.puntos_jugador2 = 0

    # Actualizar el puntaje dependiendo del ganador de la partida.
    def actualizar(self, resultado):

        # Si gana el jugador 1, incrementar su puntuacion.
        if resultado == "Jugador 1":
            self.puntos_jugador1 += 1

        # Si gana el jugador 2, incrementar su puntuacion.
        elif resultado == "Jugador 2":
            self.puntos_jugador2 += 1

    # Consultar y devolver los puntos actuales de ambos jugadores.
    def consultar(self):
        return (
            self.puntos_jugador1,
            self.puntos_jugador2
        )

    # Reiniciar el marcador y dejar los puntos en cero.
    def reiniciar(self):
        self.puntos_jugador1 = 0
        self.puntos_jugador2 = 0
