
import random

OPCIONES = ["Piedra", "Papel", "Tijera"]


def generar_opcion_automatica():
    """Genera una elección aleatoria para la computadora."""
    return random.choice(OPCIONES)


def validar_seleccion(opcion):
    """Comprueba que la selección sea válida."""
    return opcion in OPCIONES


def determinar_ganador(jugador1, jugador2):
    """Compara las elecciones y determina el resultado."""

    if not validar_seleccion(jugador1):
        return "Seleccion invalida"

    if not validar_seleccion(jugador2):
        return "Seleccion invalida"

    if jugador1 == jugador2:
        return "Empate"

    reglas = {
        "Piedra": "Tijera",
        "Papel": "Piedra",
        "Tijera": "Papel"
    }

    if reglas[jugador1] == jugador2:
        return "Jugador 1"

    return "Jugador 2"
