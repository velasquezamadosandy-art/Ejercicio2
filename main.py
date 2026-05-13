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

