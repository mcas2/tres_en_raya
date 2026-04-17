import random

from utilities import imprimir_matriz, desbichar

jugadores = ["⚪", "x"]
turno = jugadores[random.randint(0,1)]

tablero = []

def validar_tamanio_tablero():
    ancho = int(input("Introduce el ancho => "))
    largo = int(input("Introduce el largo => "))
    valido = False
    print(ancho, largo)
    while not valido:
        if (ancho >= 3 and ancho <= 10) and (largo >= 3 and largo <= 10):
            valido = True
        else:
            print("Números inválidos: mínimo 3 y máximo 10.")
            ancho = int(input("Introduce el ancho => "))
            largo = int(input("Introduce el largo => "))
    return ancho, largo

def crear_tablero():
    print("¡Bienvenido al 3 en raya!")
    ancho, largo = validar_tamanio_tablero()
    for l in range(largo):
        tablero.append([])
        for a in range(ancho):
            tablero[l].append(" ")

def pedir_posicion():
    x = int(input(f"Introduce la columna (1-{len(tablero[0])}) => "))
    while x <= 0 or x > len(tablero[0]) or esta_completa(x-1):
        if x <= 0 or x > len(tablero[0]):
            print("¡Posición incorrecta! Esa columna no existe.")
        else:
            print("¡Esa columna está llena!")
        x = int(input(f"Introduce la columna (1-{len(tablero[0])}) => "))
    return x-1

def esta_completa(columna):
    for fila in tablero:
        if fila[columna] == " ":
            return False
    return True

def poner_ficha(turno):
    c = pedir_posicion()
    for i in range(len(tablero) - 1, -1, -1):
        if tablero[i][c] == " ":
            tablero[i][c] = turno
            return i, c

def cambiar_turno(turno):
    if turno == jugadores[0]:
        return jugadores[1]
    else:
        return jugadores[0]


crear_tablero()
imprimir_matriz(tablero)

seguir = True
while seguir:
    f, c = poner_ficha(turno)
    imprimir_matriz(tablero)
    #seguir = comprobar_victoria(f, c)
    turno = cambiar_turno(turno)
print(f"¡Enhorabuena! Ha ganado.")

