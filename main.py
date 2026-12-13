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

historial_usuarios = {}

def registrar_usuarios(usuario):
    if usuario not in historial_usuarios:
        historial_usuarios[usuario] = {"Victorias":0, "Empates": 0, "Derrotas":0}

registrar_usuarios(usuario)

def registrar_resultados (usuario, resultado):
    historial_usuarios [usuario][resultado] += 1

def mostrar_historial():
    for usuario in historial_usuarios:
        print("HISTORIAL DE", usuario)
        print("Victorias", historial_usuarios[usuario]["Victorias"])
        print("Empates", historial_usuarios[usuario]["Empates"])
        print("Derrotas", historial_usuarios[usuario]["Derrotas"])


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
        registrar_resultados(usuario, "Victorias")

    elif marcador_jugador == marcador_computadora:
        print("Has empatado")
        registrar_resultados(usuario, "Empates")

    else:
        print("Qué mal :(")
        print("Has perdido")
        registrar_resultados(usuario, "Derrotas")

    print()
    
    # Preguntra de salida
    print("==" * 30)
    print()

    while True:
        print("¿Qué deseas hacer?")
        print("1. Jugar otra partida")
        print("2. Mostrar resultados")
        print("3 Cambiar de usuario")
        print("4. Salir")
        
        cierre = input("Selecciona un numero: ")
        print()
        
        if cierre == "1":
            break
        elif cierre == "2":
            mostrar_historial()
        elif cierre == "3":
            usuario = input("Ingresa tu nombre: ").title()
            registrar_usuarios(usuario)
            break
        elif cierre not in ("1" "2" "3" "4"):
            print("Opcion invalida")
            
        elif cierre == "4":
            break
    if cierre == "4":
        break