# Calculadora Avanzada
# Jorge González

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre 0"
    return a / b

def potencia(a, b):
    return a ** b

def raiz(a):
    if a < 0:
        return "Error: No se puede calcular raíz de número negativo"
    return a ** 0.5

def calculadora():
    while True:
        print("\n--- Calculadora Avanzada ---")
        print("Opciones: sumar, restar, multiplicar, dividir, potencia, raiz, salir")
        operacion = input("Ingrese la operación: ").lower()

        if operacion == "salir":
            print("¡Hasta luego!")
            break

        if operacion in ["sumar", "restar", "multiplicar", "dividir", "potencia"]:
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
            if operacion == "sumar":
                print("Resultado:", sumar(a, b))
            elif operacion == "restar":
                print("Resultado:", restar(a, b))
            elif operacion == "multiplicar":
                print("Resultado:", multiplicar(a, b))
            elif operacion == "dividir":
                print("Resultado:", dividir(a, b))
            elif operacion == "potencia":
                print("Resultado:", potencia(a, b))
        elif operacion == "raiz":
            a = float(input("Ingrese el número: "))
            print("Resultado:", raiz(a))
        else:
            print("Operación no válida. Intenta de nuevo.")

if __name__ == "__main__":
    calculadora()
