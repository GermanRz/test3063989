import os
from saludo import saludar
from despedida import despedida

def limpiar():
    os.system("cls")


def menu ():
    while True:
        limpiar()
        print("1. saludar")
        print("2. despedirse")
        print("3. salir\n")
        
        opcion=int(input("digite la opcion:  "))
        match opcion:
            case 1:
                limpiar()
                saludar()
                input("presione enter para continuar")
            case 2:
                limpiar()
                despedida()
                input("presione enter para continuar")
            case 3:
                limpiar()
                input("presione enter para salir")
                break
            case _:
                limpiar()
                print("opcion no valida")
                input("presione enter para continuar")
        


if __name__ == "__main__":
    menu()
    print("el programa ha finalizado")
