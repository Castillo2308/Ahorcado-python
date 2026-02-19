# Importar la librería random para seleccionar palabras aleatorias
import random

# Lista de palabras disponibles para jugar
palabras = ["python", "programacion", "ahorcado", "computadora", "desarrollo", "algoritmo"]
# Seleccionar una palabra aleatoria de la lista
palabra_secreta = random.choice(palabras)
# Lista para almacenar las letras que el jugador ha adivinado
letras_adivinadas = []
# Número de intentos que tiene el jugador
intentos = 5
# Variable booleana para saber si se adivinó la palabra
palabra_adivinada = False

# Mensaje de bienvenida
print("¡Bienvenido al juego de Ahorcado!")
# Mostrar el número de intentos disponibles
print(f"Tienes {intentos} intentos para adivinar la palabra")

# Bucle principal que continúa mientras haya intentos y no se haya adivinado la palabra
while intentos > 0 and not palabra_adivinada:
    # Variable para mostrar el progreso de la palabra
    progreso = ""
    # Recorrer cada letra de la palabra secreta
    for letra in palabra_secreta:
        # Si la letra ha sido adivinada, mostrarla
        if letra in letras_adivinadas:
            progreso += letra
        # Si no ha sido adivinada, mostrar un guión bajo
        else:
            progreso += "_ "
    
    # Mostrar el progreso actual de la palabra
    print(f"\nPalabra: {progreso}")
    # Mostrar los intentos restantes
    print(f"Intentos restantes: {intentos}")
    # Mostrar las letras que ya se han usado
    print(f"Letras usadas: {', '.join(letras_adivinadas)}")
    
    # Pedir al jugador que ingrese una letra y convertirla a minúscula
    letra = input("Adivina una letra: ").lower()
    
    # Verificar si la letra ya fue adivinada
    if letra in letras_adivinadas:
        # Mostrar mensaje si la letra ya fue usada
        print("Ya usaste esa letra")
    # Si la letra no ha sido adivinada
    else:
        # Agregar la letra a la lista de letras adivinadas
        letras_adivinadas.append(letra)
        
        # Verificar si la letra está en la palabra secreta
        if letra not in palabra_secreta:
            # Restar un intento si la letra no está en la palabra
            intentos -= 1
            # Mostrar mensaje indicando que la letra no está en la palabra
            print(f"La letra '{letra}' no está en la palabra")
        # Si la letra está en la palabra
        else:
            # Mostrar mensaje felicitando al jugador
            print(f"¡Bien! La letra '{letra}' está en la palabra")
    
    # Verificar si todas las letras de la palabra han sido adivinadas
    palabra_adivinada = all(letra in letras_adivinadas for letra in palabra_secreta)

# Verificar si se adivinó la palabra
if palabra_adivinada:
    # Mostrar mensaje de victoria con la palabra
    print(f"\n¡Felicidades! ¡Ganaste! La palabra era: {palabra_secreta}")
# Si se terminaron los intentos
else:
    # Mostrar mensaje de derrota con la palabra
    print(f"\n¡Game Over! La palabra era: {palabra_secreta}")
