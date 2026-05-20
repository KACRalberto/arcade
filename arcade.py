import sys
import time

# Intentamos importar los archivos de los juegos
try:
    import ajedrez
    import cuatro_en_raya
except ImportError as e:
    print(f"❌ Error al cargar los juegos: {e}")
    print("Asegúrate de que 'ajedrez.py' y 'cuatro_en_raya.py' están en la misma carpeta que este archivo.")
    sys.exit(1)

def mostrar_menu():
    print("\n" + "="*35)
    print(" 🕹️  SALÓN RECREATIVO PYTHON  🕹️")
    print("="*35)
    print("  1. Jugar al Ajedrez")
    print("  2. Jugar al 4 en Raya")
    print("  3. Salir")
    print("="*35)

def iniciar_menu():
    while True:
        mostrar_menu()
        opcion = input("Elige a qué quieres jugar (1-3): ").strip()

        if opcion == '1':
            print("\nCargando Ajedrez...\n")
            time.sleep(1) # Pequeña pausa para efecto visual
            ajedrez.jugar_ajedrez()
            
        elif opcion == '2':
            print("\nCargando 4 en Raya...\n")
            time.sleep(1)
            cuatro_en_raya.jugar()
            
        elif opcion == '3':
            print("\n¡Gracias por jugar! Cerrando el salón recreativo...\n")
            break
            
        else:
            print("\n❌ Opción no válida. Por favor, escribe 1, 2 o 3.")

if __name__ == "__main__":
    iniciar_menu()
