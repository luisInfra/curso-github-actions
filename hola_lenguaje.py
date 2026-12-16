import os

def main():
    nombre = os.getenv("USERNAME")
    print(f"¡Hola Mundo!, desde Phyton! soy {nombre} ")

    language = os.getenv("LANGUAGE")
    print(f"Su Lenguaje es: {language} ")

if __name__ == "__main__":
    main()