# Programa de Cajero Automático
# Este programa simula el funcionamiento de un cajero automático.
# Inicia con un saldo de 1000 pesos.
# Tiene un menú con 4 opciones:
# 1. Consultar saldo
# 2. Depositar dinero
# 3. Retirar dinero
# 4. Salir
# Usa while para repetir el menú,
# if / elif / else para elegir opciones
# y for para mostrar el historial de operaciones.

saldo = 1000
operaciones = []

while True:

    print("Menu del Cajero")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir")

opcion = input("Elige una opcion: ")

if opcion == "1":
        print("Tu saldo actual es:", saldo)
        operaciones = ["Consulta de saldo"]

elif opcion == "2":
        deposito = int(input("Ingrese el dinero a depositar: "))

        if deposito > 0:
            saldo = saldo + deposito
            print("Deposito realizado")
            print("Nuevo saldo:", saldo)
            operaciones = ["Deposito realizado"]
        else:
            print("Monto invalido")

elif opcion == "3":
        retiro = int(input("Ingrese el dinero a retirar: "))

        if retiro > 0 and retiro <= saldo:
            saldo = saldo - retiro
            print("Retiro realizado")
            print("Nuevo saldo:", saldo)
            operaciones = ["Retiro realizado"]
        else:
            print("Fondos insuficientes")

elif opcion == "4":
       print("Saliendo del programa...")

else:
        print("Opcion no valida")

print("Historial")

for operacion in operaciones:
    print("-", operacion)

print("Saldo final:", saldo)