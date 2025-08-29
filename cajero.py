import os

isActive = True
while isActive:
    os.system("clear")
    print("Bienvenido a su cajero")

    saldo = 100000

    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("0. Salir")
    opcion=int(input("Elija una opcion:"))

    match opcion:
        case 1:
            print("Tu saldo es : {saldo}")
            input("Presiona enter")
        case 2:
            depositar = float(input("Ingresa saldo a depositar:"))
            nuevo= (saldo) + (depositar)
            print("Su nuevo saldo es : {nuevo}")
            input("Presiona enter")
