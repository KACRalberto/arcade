import chess

def imprimir_tablero(board):
    """Imprime el tablero de forma un poco más visual en la consola."""
    print("\n  a b c d e f g h")
    print("  ----------------")
    
    # chess.Board() imprime el tablero como un string, lo modificamos un poco
    filas = str(board).split("\n")
    for i, fila in enumerate(filas):
        numero_fila = 8 - i
        print(f"{numero_fila}|{fila}|{numero_fila}")
        
    print("  ----------------")
    print("  a b c d e f g h\n")

def jugar_ajedrez():
    # Inicializa el tablero en la posición inicial estándar
    board = chess.Board()

    print("¡Bienvenido al Ajedrez en Python!")
    print("Introduce tus movimientos en notación algebraica (ej. e4, Nf3, O-O para enroque).")
    print("Escribe 'q' o 'salir' para terminar el juego.\n")

    # Bucle principal del juego
    while not board.is_game_over():
        imprimir_tablero(board)
        
        # Determinar de quién es el turno
        turno_actual = "Blancas" if board.turn == chess.WHITE else "Negras"
        print(f"Turno de las {turno_actual}.")
        
        # Si hay jaque, avisar al jugador
        if board.is_check():
            print("¡JAQUE!")

        # Pedir movimiento
        movimiento_str = input("Tu movimiento: ").strip()

        # Opción para salir
        if movimiento_str.lower() in ['q', 'salir']:
            print("Juego cancelado por el usuario.")
            return

        try:
            # Parsear el string a un movimiento válido de ajedrez
            movimiento = board.parse_san(movimiento_str)
            
            # Si el movimiento es legal, ejecutarlo
            if movimiento in board.legal_moves:
                board.push(movimiento)
            else:
                print("Movimiento ilegal. Por favor, intenta de nuevo.")
                
        except ValueError:
            print("❌ Formato inválido o movimiento imposible. Usa notación como 'e4', 'Nxc3', etc.")

    # Fin del juego
    imprimir_tablero(board)
    print("¡JUEGO TERMINADO!")
    
    # Determinar el resultado
    if board.is_checkmate():
        ganador = "Negras" if board.turn == chess.WHITE else "Blancas"
        print(f"¡Jaque Mate! Ganan las {ganador}.")
    elif board.is_stalemate():
        print("Empate: Rey ahogado.")
    elif board.is_insufficient_material():
        print("Empate: Material insuficiente para dar jaque mate.")
    elif board.is_seventyfive_moves():
        print("Empate: Regla de los 75 movimientos.")
    elif board.is_fivefold_repetition():
        print("Empate: Repetición de posición.")
    
    print(f"Resultado oficial: {board.result()}")

if __name__ == "__main__":
    jugar_ajedrez()
