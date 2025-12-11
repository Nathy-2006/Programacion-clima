# -----------------------------------------------------------------
# Nombre: NATHALIA TERESA BARREIRO CASTRO
# PROGRAMACIÓN ORIENTADO A OBJETOS (E)
# Programa: Promedio Semanal de Temperaturas (POO)
# Descripción:
#   Utiliza una clase para representar el clima semanal,
#   encapsulando los datos y métodos para registrar temperaturas
#   y calcular el promedio.
# -----------------------------------------------------------------

class ClimaSemanal:
    def __init__(self):
        # Atributo encapsulado (lista privada)
        self.__temperaturas = []
        self.dias = ["Lunes", "Martes", "Miércoles", "Jueves", 
                     "Viernes", "Sábado", "Domingo"]

    # Método para registrar las temperaturas
    def ingresar_temperaturas(self):
        print("\n--- Ingreso de temperaturas semanales (POO) ---")

        for dia in self.dias:
            while True:
                try:
                    temp = float(input(f"Ingrese la temperatura del {dia}: "))
                    self.__temperaturas.append(temp)
                    break
                except ValueError:
                    print("Error: ingrese un número válido.")

    # Método para calcular el promedio semanal
    def calcular_promedio(self):
        if len(self.__temperaturas) == 0:
            return 0
        return sum(self.__temperaturas) / len(self.__temperaturas)

    # Método para mostrar el resumen
    def mostrar_resultado(self):
        promedio = self.calcular_promedio()
        print("\nEl promedio semanal de temperatura es:", round(promedio, 2), "°C")



# Programa principal utilizando la clase
def main():
    clima = ClimaSemanal()  # Objeto de la clase
    clima.ingresar_temperaturas()
    clima.mostrar_resultado()


if __name__ == "__main__":
    main()
