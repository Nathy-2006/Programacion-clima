# -------------------------------------------------------------
# Nombre: NATHALIA TERESA BARREIRO CASTRO
# PROGRAMACIÓN ORIENTADO A OBJETOS (E)
# Programa: Promedio Semanal de Temperaturas (Programación Tradicional)
# Descripción:
#   Solicita al usuario las temperaturas de cada día de la semana
#   y calcula el promedio semanal.
# -------------------------------------------------------------

# Función para solicitar al usuario la temperatura de cada día
def ingresar_temperaturas():
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    temperaturas = []

    print("\n--- Ingreso de temperaturas semanales ---")

    for dia in dias:
        while True:
            try:
                temp = float(input(f"Ingrese la temperatura del {dia}: "))
                temperaturas.append(temp)
                break
            except ValueError:
                print("Error: ingrese un número válido.")
    
    return temperaturas


# Función para calcular el promedio semanal
def calcular_promedio(temperaturas):
    return sum(temperaturas) / len(temperaturas)


# Función principal del programa
def main():
    temps = ingresar_temperaturas()
    promedio = calcular_promedio(temps)
    
    print("\nEl promedio semanal de temperatura es:", round(promedio, 2), "°C")


# Llamado al programa principal
if __name__ == "__main__":
    main()


# Función para solicitar al usuario la temperatura de cada día
def ingresar_temperaturas():
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    temperaturas = []

    print("\n--- Ingreso de temperaturas semanales ---")

    for dia in dias:
        while True:
            try:
                temp = float(input(f"Ingrese la temperatura del {dia}: "))
                temperaturas.append(temp)
                break
            except ValueError:
                print("Error: ingrese un número válido.")
    
    return temperaturas


# Función para calcular el promedio semanal
def calcular_promedio(temperaturas):
    return sum(temperaturas) / len(temperaturas)


# Función principal del programa
def main():
    temps = ingresar_temperaturas()
    promedio = calcular_promedio(temps)
    
    print("\nEl promedio semanal de temperatura es:", round(promedio, 2), "°C")


# Llamado al programa principal
if __name__ == "__main__":
    main()
