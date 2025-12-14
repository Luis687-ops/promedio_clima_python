# ---------------------------------------------
# Programa: Promedio semanal del clima
# Enfoque: Programación Orientada a Objetos (POO)
# ---------------------------------------------

class ClimaSemanal:
    """
    Clase que representa el clima semanal.
    Aplica encapsulamiento al manejar las temperaturas.
    """

    def __init__(self):
        # Atributo privado para almacenar las temperaturas
        self.__temperaturas = []

    def ingresar_temperaturas(self):
        """
        Método para ingresar las temperaturas diarias.
        """
        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura del día {dia}: "))
            self.__temperaturas.append(temp)

    def calcular_promedio(self):
        """
        Método que calcula el promedio semanal.
        """
        return sum(self.__temperaturas) / len(self.__temperaturas)


# Clase hija para demostrar herencia (opcional)
class ClimaDetallado(ClimaSemanal):
    """
    Clase que hereda de ClimaSemanal.
    Aplica herencia y polimorfismo.
    """

    def mostrar_promedio(self):
        promedio = self.calcular_promedio()
        print(f"El promedio semanal de temperatura es: {promedio:.2f} °C")


# Ejecución del programa
print("Cálculo del promedio semanal del clima (POO)")
clima = ClimaDetallado()
clima.ingresar_temperaturas()
clima.mostrar_promedio()
