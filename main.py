# Aqui empieza el juego
print("BIENVENIDO A PIEDRA PAPEL O TIJERA")
print("¿Serás el mejor en esto?")
print()

# Presiona ENTER para comenzar
print("presiona ENTER para empezar")
input("")
# El usuario guardará su nombre y se le explicarán las reglas del juego
usuario = input("Ingresa tu nombre: ").title()
# También normalicé la el nombre del usuario
print("_"*60)
print()
print("Hola", usuario, "te explico las reglas del juego")
print()

print("1. Piedra gana a Tijera")
print("2. Tijera gana a Papel")
print("3. Papel gana a Piedra")

# Cada ronda ganada suma un punto que se sumará al final de la partida. 
print("Cada partida dura 3 rondas")

print()
print("presiona ENTER para continuar")
input("")

# Aquí pongo las reglas
opciones = ("Piedra", "Papel", "Tijera")
gana = {"Piedra": "Tijera", "Tijera": "Papel", "Papel": "Piedra"}

historial_usuario = []


while True:
    marcador_jugador = 0
    marcador_computadora = 0

    for ronda in range(1, 4):
        print()
        print("_" * 60)
        print()
        print ("RONDA", ronda, "DE 3")
        print("Elije tu opción: Piedra, Papel o Tijera")
        eleccion_usuario = input("").capitalize()
        
        while eleccion_usuario not in opciones:
            print()
            print("Tu opción es invalida. Elige Piedra, Papel o Tijera.")
            eleccion_usuario = input("").capitalize()
        
        print()
        print("Elegiste:", eleccion_usuario)

        import random
        eleccion_computadora = random.choice(opciones)
        print("Computadora eligio: ", eleccion_computadora)

        print()
        if eleccion_usuario == eleccion_computadora:
            print("EMPASTE ESTA RONDA")

        elif gana[eleccion_usuario] == eleccion_computadora:
            print("GANASTE ESTA RONDA")
            marcador_jugador += 1
        else:
            print("PERDISTE ESTA RONDA")
            marcador_computadora += 1
    
    print()
    print("_" * 60)
    print()
    print("PUNTAJE FINAL:")
    print(usuario,"=", marcador_jugador)
    print("Computadora", "=", marcador_computadora)
    print()
    if marcador_jugador > marcador_computadora:
        print("FELICIDADES GANASTE LA PARTIDA")
    elif marcador_jugador == marcador_computadora:
        print("Has empatado")
    else:
        print("Qué mal :()")
        print("Has perdido")

    print()
    
    # Preguntra de salida
    print("==" * 30)
    print()
    print("¿Quieres jugar otra partida?")
    print("1. Jugar")
    print("2. Salir")
    cierre = input("Selecciona un numero: ")
    print()
    print("==" * 30)

    if cierre not in("1", "2"):
        print("Opcion invalida")
        print()
        print("1. Jugar")
        print("2. Salir")
        cierre = input("Escribe un numero: ")
    if cierre == "2":
        break