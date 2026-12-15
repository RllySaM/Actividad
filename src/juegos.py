from colorama import init, Fore, Style
from numpy import random

init(autoreset=True)

#La idea de los juegos fue dada por la IA :D
def mostrar_menujuegos():
    print(Fore.CYAN + Style.BRIGHT + "=" * 40)
    print(Fore.YELLOW + Style.BRIGHT + "      Juegos en python")
    print(Fore.CYAN + Style.BRIGHT + "=" * 40)
    print(Fore.WHITE + "  1. " + Fore.GREEN + "Adivinar el número")
    print(Fore.WHITE + "  2. " + Fore.MAGENTA + "Lanzar dados")
    print(Fore.WHITE + "  3. " + Fore.RED + "Salir")
    print(Fore.CYAN + "=" * 40)

#Juego de las adivinanzas :S
def jugar_adivinanza():
    print(Fore.GREEN + "\n--- Adivina el número ---")
    secreto = random.randint(1, 100)
    intentos = 0
    maximo_intentos = 7

    while intentos < maximo_intentos:
        try:
            numero = int(input(Fore.WHITE + f"Intento {intentos + 1}/{maximo_intentos}: "))
        except ValueError:
            print(Fore.RED + "Debes ingresar un número válido para seguir jugando.")
            continue

        intentos += 1
        if numero < secreto:
            print(Fore.YELLOW + "Muy bajo, intenta de nuevo.")
        elif numero > secreto:
            print(Fore.YELLOW + "Muy alto, intenta de nuevo.")
        else:
            print(Fore.GREEN + Style.BRIGHT + f"¡Felicitaciones! Adivinaste en {intentos} intentos crack.")
            return

    print(Fore.RED + f"Pailas quedaste sin intentos. El número era {secreto}.")
    
    #Juego de dados :3
def jugar_dados():
    print(Fore.MAGENTA + "\n--- Lanzar los dados ---")

    try:
        cantidad = int(input(Fore.WHITE + "¿Cuántos dados queres lanzar? (Del 1 al 5): "))
        if not 1 <= cantidad <= 5:
            print(Fore.RED + "Oe la cantidad de dados debe estar entre 1 y 5.")
            return
    except ValueError:
        print(Fore.RED + "Debes ingresar un número entero válido.")
        return

    try:
        caras = int(input(Fore.WHITE + "¿Cuántas caras queres que tenga cada dado? (6/8/10/12/20): "))
        if caras not in [6, 8, 10, 12, 20]:
            print(Fore.RED + "Oe las caras permitidas son 6, 8, 10, 12 o 20.")
            return
    except ValueError:
        print(Fore.RED + "Debes ingresar un número entero válido.")
        return

    resultados = [random.randint(1, caras) for _ in range(cantidad)]
    print(Fore.CYAN + f"Resultados: {resultados}")
    print(Fore.GREEN + Style.BRIGHT + f"Total: {sum(resultados)}")

##
def main():
    while True:
        mostrar_menujuegos()
        opcion = input(Fore.WHITE + Style.BRIGHT + "Escoja una opción (1/2/3): ").strip()

        if opcion == "1":
            jugar_adivinanza()
        elif opcion == "2":
            jugar_dados()
        elif opcion == "3":
            print(Fore.RED + "¡Gracias por jugar! que te vaya bien ome.")
            break
        else:
            print(Fore.RED + "Esa opción es invalida. Escribe 1, 2 o 3.")

if __name__ == "__main__":  
    main()