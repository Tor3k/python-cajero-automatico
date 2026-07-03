saldo = 100000
SALDO = [saldo]
opcion = ''
while opcion != '4':
    opcion = input('-------- CAJERO --------\n1. Ver saldo\n2. Depositar dinero\n3. Retirar dinero\n4. Salir')
    if opcion == '1':
        print (saldo)
    elif opcion == '2':
        depo = int(input('Cuanto dinero desea depositar: '))
        for nuevo_saldo in SALDO:
            saldo = saldo + depo
            print ('su nuevo saldo es de:',saldo)
    elif opcion == '3':
        reti = int(input('Cuanto dinero desea retirar: '))
        for nuevo_saldo in SALDO:
            saldo = saldo - reti
            print ('su nuevo saldo es de:', saldo)