from utils.colors import imprimir_titulo, advertencia, exito
from conversor import longitud, peso, temperatura

def mostrar_menu():
    while True:
        try:
            imprimir_titulo("Conversor de Unidades")
            print("1. longitud")
            print("2. peso")
            print("3. temperatura")
            print("0. Salir")

            opcion = input("Seleccione una opción: ")
            if opcion == '1':
                longitud.convertir()
            elif opcion == '2':
                peso.convertir()
            elif opcion == '3':
                temperatura.convertir()
            elif opcion == '0':
                exito("¡Gracias por usar el conversor de unidades!")
                break
            else:
                advertencia("Opción inválida. Por favor, seleccione una opción válida.")
        except:
            advertencia("Ocurrió un error inesperado. Por favor, intente nuevamente.")