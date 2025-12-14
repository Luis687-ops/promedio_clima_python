# ---------------------------------------------
# Programa: Promedio semanal del clima
# Enfoque: Programación Tradicional
# ---------------------------------------------

def ingresar_temperaturas():
    """
    Función para ingresar las temperaturas diarias de la semana.
    Retorna una lista con 7 valores.
    """
    temperaturas = []
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)
    return temperaturas


def calcular_promedio(temperaturas):
    """
    Función que calcula el promedio semanal
    a partir de una lista de temperaturas.
    """
    suma = sum(temperaturas)
    promedio = suma / len(temperaturas)
    return promedio


def main():
    """
    Función principal que organiza la ejecución del programa.
    """
    print("Cálculo del promedio semanal del clima")
    temperaturas = ingresar_temperaturas()
    promedio_semanal = calcular_promedio(temperaturas)
    print(f"El promedio semanal de temperatura es: {promedio_semanal:.2f} °C")


# Ejecución del programa
main()
