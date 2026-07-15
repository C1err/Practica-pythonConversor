from colorama import Fore, Style, init

init(autoreset=True)

def imprimir_titulo(texto):
    print(Fore.CYAN + "\n" + texto + "\n" )

def advertencia(texto):
        print(Fore.RED + Style.BRIGHT + texto)

def exito(texto):
    print(Fore.GREEN + Style.BRIGHT + texto)

def info(texto):
    print(Fore.BlUE  + texto)

def resultado_colorido(texto, tipo='info'):
    if tipo == 'Calido':
        print(Fore.YELLOW + Style.BRIGHT + texto)
    elif tipo == 'Frio':
        print(Fore.BLUE + Style.BRIGHT + texto)
    elif tipo == 'neutro':
        print(Fore.MAGENTA + Style.BRIGHT + texto)
    else:
        print(Fore.WHITE + texto)