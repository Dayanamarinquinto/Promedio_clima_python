# PROGRAMACIÓN TRADICIONAL
# Cálculo del promedio semanal del clima

def ingresar_temperaturas():
    """
    Solicita al usuario las temperaturas de 7 días
    y las guarda en una lista.
    """
    temperaturas = []
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)
    return temperaturas


def calcular_promedio(temperaturas):
    """
    Calcula el promedio semanal de las temperaturas.
    """
    return sum(temperaturas) / len(temperaturas)


def main():
    temps = ingresar_temperaturas()
    promedio = calcular_promedio(temps)
    print("El promedio semanal del clima es:", promedio)


main()