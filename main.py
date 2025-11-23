import random
import string

def generar_contraseña(longitud, usar_mayus, usar_minus, usar_numeros, usar_simbolos):
    caracteres = ""
    if usar_mayus:
        caracteres += string.ascii_uppercase
    if usar_minus:
        caracteres += string.ascii_lowercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation

    if not caracteres:
        return None  

    contraseña = "".join(random.choice(caracteres) for _ in range(longitud))
    return contraseña


def main():
    print("🔐 Generador de contraseñas seguras")

    longitud = int(input("Longitud de la contraseña (recomendado 12+): "))
    cantidad = int(input("¿Cuántas contraseñas quieres generar?: "))

    usar_mayus = input("¿Usar mayúsculas? (s/n): ").lower() == "s"
    usar_minus = input("¿Usar minúsculas? (s/n): ").lower() == "s"
    usar_numeros = input("¿Usar números? (s/n): ").lower() == "s"
    usar_simbolos = input("¿Usar símbolos? (s/n): ").lower() == "s"

    if not any([usar_mayus, usar_minus, usar_numeros, usar_simbolos]):
        print("Debes seleccionar al menos un tipo de carácter.")
        return

    contraseñas = []
    for _ in range(cantidad):
        contraseñas.append(generar_contraseña(longitud, usar_mayus, usar_minus, usar_numeros, usar_simbolos))

    print("\nTus contraseñas generadas:")
    for c in contraseñas:
        print(c)

    
    guardar = input("\n¿Quieres guardar las contraseñas en un archivo? (s/n): ").lower() == "s"
    if guardar:
        with open("contraseñas.txt", "w") as f:
            for c in contraseñas:
                f.write(c + "\n")
        print("Contraseñas guardadas en 'contraseñas.txt'")

if __name__ == "__main__":
    main()
