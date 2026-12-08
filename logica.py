
# =====================================================
# PROYECTO: PIEDRA, PAPEL O TIJERA
# ARCHIVO: logica.py
# DESCRIPCION: Contiene las reglas y la logica del juego.
# =====================================================

# Importar la libreria random para generar elecciones aleatorias.
import random


# Lista de opciones disponibles para jugar.
OPCIONES = ["Piedra", "Papel", "Tijera"]


# =====================================================
# GENERAR OPCION AUTOMATICA
# =====================================================

def generar_opcion_automatica():
    """
    Genera una eleccion aleatoria para la computadora.
    La funcion selecciona una opcion de la lista OPCIONES.
    """

    # Elegir aleatoriamente entre piedra, papel y tijera.
    return random.choice(OPCIONES)


# =====================================================
# VALIDAR SELECCION
# =====================================================

def validar_seleccion(opcion):
    """
    Comprueba que la seleccion realizada por el jugador
    corresponda a una de las opciones permitidas.
    """

    # Retornar True si la opcion es valida, caso contrario False.
    return opcion in OPCIONES


# =====================================================
# DETERMINAR GANADOR
# =====================================================

def determinar_ganador(jugador1, jugador2):
    """
    Compara las elecciones de ambos participantes
    y determina quien gana o si existe un empate.
    """

    # Verificar que la seleccion del jugador 1 sea valida.
    if not validar_seleccion(jugador1):
        return "Seleccion invalida"

    # Verificar que la seleccion del jugador 2 sea valida.
    if not validar_seleccion(jugador2):
        return "Seleccion invalida"

    # Comprobar si ambos jugadores seleccionaron lo mismo.
    if jugador1 == jugador2:
        return "Empate"

    # Diccionario que contiene las reglas para determinar
    # que opcion gana frente a cada una de las demas.
    reglas = {
        "Piedra": "Tijera",  # Piedra gana a Tijera.
        "Papel": "Piedra",   # Papel gana a Piedra.
        "Tijera": "Papel"    # Tijera gana a Papel.
    }

    # Comprobar si la eleccion del jugador 1 gana al jugador 2.
    if reglas[jugador1] == jugador2:
        return "Jugador 1"

    # Si no gana el jugador 1 y tampoco existe empate,
    # entonces el ganador es el jugador 2.
    return "Jugador 2"
