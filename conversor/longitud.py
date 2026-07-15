from utils.colors import imprimir_titulo, advertencia, resultado_colorido

def convertir():
   while True:
        imprimir_titulo("Conversor de Longitud")
        print("1. Kms a Millas")
        print("2. Millas a Kms")
        print("3. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "3":
            return

        if opcion not in ("1", "2"):
            advertencia("Opción inválida. Intente nuevamente.")
            continue

        try:
            valor = float(input("Ingrese el valor a convertir: "))

            if opcion == "1":
                resultado = valor * 0.621371
                resultado_colorido(f"{valor} Kms son {resultado:.2f} Millas",tipo="neutro")

            elif opcion == "2":
                resultado = valor / 0.621371
                resultado_colorido(f"{valor} Millas son {resultado:.2f} Kms",tipo="neutro")

            input("\nPresione Enter para continuar...")

        except ValueError:
            advertencia("Por favor, ingrese un valor numérico válido.")
