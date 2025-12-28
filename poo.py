class ClimaSemanal:
    def __init__(self):
        self.temperaturas = []

    def ingresar_temperatura(self, temperatura):
        self.temperaturas.append(temperatura)

    def calcular_promedio(self):
        if len(self.temperaturas) == 0:
            return 0
        return sum(self.temperaturas) / len(self.temperaturas)


# Programa principal
clima = ClimaSemanal()

print("Ingrese las temperaturas diarias de la semana:")

for dia in range(1, 8):
    temp = float(input(f"Día {dia}: "))
    clima.ingresar_temperatura(temp)

promedio = clima.calcular_promedio()
print(f"\nEl promedio semanal de temperatura es: {promedio:.2f} °C")