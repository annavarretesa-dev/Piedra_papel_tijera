
class Marcador:

    def __init__(self):
        self.puntos_jugador1 = 0
        self.puntos_jugador2 = 0

    def actualizar(self, resultado):
        if resultado == "Jugador 1":
            self.puntos_jugador1 += 1

        elif resultado == "Jugador 2":
            self.puntos_jugador2 += 1

    def consultar(self):
        return (
            self.puntos_jugador1,
            self.puntos_jugador2
        )

    def reiniciar(self):
        self.puntos_jugador1 = 0
        self.puntos_jugador2 = 0
