import os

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
                print("hola")
                input("presione enter para continuar")
            case 2:
                limpiar()
                print("adios")
                input("presione enter para continuar")
            case 3:
                limpiar()
                input("presione enter para salir")
                break
            case _:
                limpiar()
                print("opcion no valida")
                input("presione enter para continuar")
        
menu()
print("el programa ha finalizado")


