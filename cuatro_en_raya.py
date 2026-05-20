FILAS = 6
COLUMNAS = 7

def crear_tablero():
    """Crea una matriz de 6x7 llena de espacios en blanco."""
    return [[' ' for _ in range(COLUMNAS)] for _ in range(FILAS)]

def imprimir_tablero(tablero):
    """Muestra el tablero en la consola con formato de cuadrícula."""
    print("\n  1   2   3   4   5   6   7")
    print("+" + "---+" * COLUMNAS)
    for fila in tablero:
        print("| " + " | ".join(fila) + " |")
        print("+" + "---+" * COLUMNAS)
    print()

def es_columna_valida(tablero, col):
    """Verifica que la columna exista y que no esté llena."""
    return 0 <= col < COLUMNAS and tablero[0][col] == ' '

def soltar_ficha(tablero, col, ficha):
    """Deja caer la ficha a la posición más baja disponible en la columna."""
    # Recorremos la columna desde la última fila hacia arriba
    for fila in range(FILAS - 1, -1, -1):
        if tablero[fila][col] == ' ':
            tablero[fila][col] = ficha
            return

def comprobar_victoria(tablero, ficha):
    """Revisa si hay 4 fichas iguales conectadas."""
    # 1. Comprobar horizontales
    for c in range(COLUMNAS - 3):
        for f in range(FILAS):
            if tablero[f][c] == ficha and tablero[f][c+1] == ficha and tablero[f][c+2] == ficha and tablero[f][c+3] == ficha:
                return True

    # 2. Comprobar verticales
    for c in range(COLUMNAS):
        for f in range(FILAS - 3):
            if tablero[f][c] == ficha and tablero[f+1][c] == ficha and tablero[f+2][c] == ficha and tablero[f+3][c] == ficha:
                return True

    # 3. Comprobar diagonales positivas (/)
    for c in range(COLUMNAS - 3):
        for f in range(3, FILAS):
            if tablero[f][c] == ficha and tablero[f-1][c+1] == ficha and tablero[f-2][c+2] == ficha and tablero[f-3][c+3] == ficha:
                return True

    # 4. Comprobar diagonales negativas (\)
    for c in range(COLUMNAS - 3):
        for f in range(FILAS - 3):
            if tablero[f][c] == ficha and tablero[f+1][c+1] == ficha and tablero[f+2][c+2] == ficha and tablero[f+3][c+3] == ficha:
                return True

    return False

def tablero_lleno(tablero):
    """Revisa si hay empate (la primera fila de todas las columnas está ocupada)."""
    for c in range(COLUMNAS):
        if tablero[0][c] == ' ':
            return False
    return True

def jugar():
    tablero = crear_tablero()
    fichas = ['X', 'O']
    turno = 0 # 0 es para Jugador 1 ('X'), 1 es para Jugador 2 ('O')

    print("¡Bienvenido a 4 en Raya!")
    
    while True:
        imprimir_tablero(tablero)
        ficha_actual = fichas[turno]
        jugador_actual = f"Jugador {turno + 1}"

        # 1. Pedir movimiento
        entrada = input(f"{jugador_actual} ({ficha_actual}), elige una columna (1-7): ").strip()

        # 2. Validar que sea un número
        if not entrada.isdigit():
            print("❌ Por favor, introduce un número válido.")
            continue
            
        col = int(entrada) - 1

        # 3. Validar que la columna sea correcta
        if not es_columna_valida(tablero, col):
            print("❌ Columna inválida o llena. Intenta de nuevo.")
            continue

        # 4. Ejecutar movimiento
        soltar_ficha(tablero, col, ficha_actual)

        # 5. Comprobar condiciones de fin de partida
        if comprobar_victoria(tablero, ficha_actual):
            imprimir_tablero(tablero)
            print(f"🎉 ¡Felicidades! ¡El {jugador_actual} ({ficha_actual}) ha ganado!")
            break

        if tablero_lleno(tablero):
            imprimir_tablero(tablero)
            print("🤝 ¡Es un empate! El tablero está lleno.")
            break

        # 6. Cambiar el turno
        turno += 1
        turno = turno % 2 # Alterna entre 0 y 1

if __name__ == "__main__":
    jugar()
