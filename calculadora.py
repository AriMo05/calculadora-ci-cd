
def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


def main():
    print("===== CALCULADORA CI/CD =====")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    opcion = input("Seleccione una operacion: ")

    if opcion not in ("1", "2", "3", "4"):
        print("Opcion no valida")
        return

    try:
        a = float(input("Ingrese el primer numero: "))
        b = float(input("Ingrese el segundo numero: "))

        if opcion == "1":
            resultado = sumar(a, b)
        elif opcion == "2":
            resultado = restar(a, b)
        elif opcion == "3":
            resultado = multiplicar(a, b)
        else:
            resultado = dividir(a, b)

        print("Resultado:", resultado)

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
