# Programa en Python usando Programación Orientada a Objetos (POO)
# Registro de temperaturas diarias y cálculo del promedio semanal

class ClimaDiario:
    """
    Clase que representa la información del clima diario
    """

    def __init__(self, temperatura):
        # Atributo encapsulado
        self._temperatura = temperatura

    def get_temperatura(self):
        return self._temperatura

    def set_temperatura(self, temperatura):
        self._temperatura = temperatura


class ClimaSemanal(ClimaDiario):
    """
    Clase que hereda de ClimaDiario y maneja el clima semanal
    """

    def __init__(self):
        self._temperaturas = []

    def ingresar_temperaturas(self):
        """
        Método para ingresar las temperaturas de la semana
        """
        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura del día {dia}: "))
            self._temperaturas.append(ClimaDiario(temp))

    def calcular_promedio(self):
        """
        Método para calcular el promedio semanal
        """
        suma = 0
        for clima in self._temperaturas:
            suma += clima.get_temperatura()

        return suma / len(self._temperaturas)


def main():
    print("REGISTRO DE TEMPERATURAS SEMANALES (POO)\n")

    clima = ClimaSemanal()
    clima.ingresar_temperaturas()

    promedio = clima.calcular_promedio()
    print(f"\nEl promedio semanal de temperatura es: {promedio:.2f}")


if __name__ == "__main__":
    main()