from utils.colors import imprimir_titulo, advertencia, resultado_colorido

def convertir():
    while True:
        imprimir_titulo("Conversor de Peso")
        print("1. Kgs a Libras")
        print("2. Libras a Kgs")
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
                resultado = valor * 2.20462
                resultado_colorido(f"{valor} Kg son {resultado:.2f} Lb", tipo="neutro")

            elif opcion == "2":
                resultado = valor / 2.20462
                resultado_colorido(f"{valor} Lb son {resultado:.2f} Kg", tipo="neutro")
            input("\nPresione Enter para continuar...")

        except ValueError:
            advertencia("Por favor, ingrese un valor numérico válido.")

