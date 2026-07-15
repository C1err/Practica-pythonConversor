from utils.colors import imprimir_titulo, advertencia, resultado_colorido


def convertir():
   while True:
        imprimir_titulo("Conversor de Temperatura")
        print("1. Celsius a Fahrenheit")
        print("2. Fahrenheit a Celsius")
        print("3. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "3":
            return

        if opcion not in ("1", "2"):
            advertencia("Opción inválida. Por favor, seleccione 1, 2 o 3.")
            continue

        try:
            valor = float(input("Ingrese el valor a convertir: "))

            if opcion == "1":
                resultado = (valor * 9/5) + 32
                tipo = "frio" if resultado < 20 else "calido" if resultado > 30 else "neutro"
                resultado_colorido(f"{valor} °C son {resultado:2f} °F", tipo)

            elif opcion == "2":
                resultado = (valor - 32) * 5/9
                tipo = "frio" if resultado < 20 else "calido" if resultado > 30 else "neutro"
                resultado_colorido(f"{valor} °F son {resultado:2f} °C", tipo)

        except ValueError:
            advertencia("Por favor, ingrese un valor numérico válido.")  