# Juego Piedra, Papel o Tijera - Paso 1 y 2
# Funcionalidades: Jugar contra la computadora, llevar marcador, jugar de nuevo
import random

# Variables para el marcador
victorias_jugador = 0
victorias_computadora = 0
empates = 0

opciones = ["piedra", "papel", "tijera"]

print("===== JUEGO PIEDRA, PAPEL O TIJERA =====")
print("Piedra le gana a Tijera, Tijera a Papel y Papel a Piedra")

# Bucle principal: permite jugar varias veces hasta que el usuario decida salir
while True:
    print("\n--- Nueva ronda ---")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Salir y ver marcador")

    opcion = input("Elige una opción (1-4): ").strip()

    # Condicional: salir del juego
    if opcion == "4":
        break

    # Condicional: validar opción
    if opcion not in ["1", "2", "3"]:
        print("Opción no válida, intenta de nuevo")
        continue

    # Convertir número a jugada
    jugada_jugador = opciones[int(opcion) - 1]
    # La computadora elige al azar
    jugada_computadora = random.choice(opciones)

    print(f"Tú elegiste: {jugada_jugador}")
    print(f"La computadora eligió: {jugada_computadora}")

    # Condicionales: determinar ganador
    if jugada_jugador == jugada_computadora:
        print("¡Empate!")
        empates += 1
    elif (jugada_jugador == "piedra" and jugada_computadora == "tijera") or \
         (jugada_jugador == "tijera" and jugada_computadora == "papel") or \
         (jugada_jugador == "papel" and jugada_computadora == "piedra"):
        print("¡Ganaste esta ronda!")
        victorias_jugador += 1
    else:
        print("Perdiste esta ronda")
        victorias_computadora += 1

# Mostrar marcador final
print("\n===== MARCADOR FINAL =====")
print(f"Victorias tuyas: {victorias_jugador}")
print(f"Victorias computadora: {victorias_computadora}")
print(f"Empates: {empates}")

# Condicional final: quién ganó el juego
if victorias_jugador > victorias_computadora:
    print("¡Eres el ganador final!")
elif victorias_computadora > victorias_jugador:
    print("La computadora ganó esta vez")
else:
    print("Quedaron empatados")