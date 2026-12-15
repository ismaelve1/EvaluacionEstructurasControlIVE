#Ismael Villatoro Elgaz
#Ejercicio 5 A: Saldo
#Escribe un programa que simule un cajero automático. Primero pide el saldo inicial y después muestra este menú hasta que se elija salir:
#1. Ingresar  2. Retirar  3. Consultar saldo  4. Salir
#Ingresar: pide una cantidad mayor que 0 y la suma al saldo.
#Retirar: pide una cantidad que debe ser múltiplo de 10 y no mayor que el saldo. Si es correcta, la resta del saldo y muestra cuántos billetes de 50, 20 y 10 € entrega, usando el menor número posible.
#Consultar saldo: muestra el saldo actual.
#Salir: termina y muestra el número de operaciones realizadas (ingresos y retiradas correctos) y el saldo final.
#Las cantidades no válidas y las opciones que no existen deben mostrar un mensaje de error. Los saldos se muestran con dos decimales.

#primero declaro las variables
opcion = 0
operaciones = 0

#pido el saldo inicial con float
saldo = float(input("Saldo inicial (€): "))

#uso el while para que cada vez que haces algo vuelva a darte las opciones, te doy las cuatro opciones y el valor de opcion para que elijas una
while opcion != 4:
    print("1. Ingresar")
    print("2. Retirar")
    print("3. Consultar saldo")
    print("4. Salir")
    opcion = int(input("Opción: "))

#si la opcion es 1 hace el proceso de ingresar. uso el if para ver si la opcion elegida es 1, 2, 3 o 4
    if opcion == 1:
        #te pregunta cuanto quieres ingresar
        ingreso = float(input("Cantidad a ingresar (€): "))
#si el ingreso es mayor que cero lo suma al saldo
        if ingreso > 0:
            saldo = saldo + ingreso
#cada ingreso correcto suma una operacion
            operaciones = operaciones + 1
            print(f"Ingreso realizado. Saldo: {saldo:.2f} €")
#de lo contrario uso el else para decirte que el importe debe ser mayor que 0
        else:
            print("Error: el importe debe ser mayor que 0")

#usando elif, si eliges la opcion 2, hace el proceso de retirar
    elif opcion == 2:
        retirada = int(input("Cantidad a retirar (multiplo de 10 €): "))
#si la retirada es igual o menor a cero o no es multiplo de diez te da error y te dice que el importe debe ser múltiplo de 10
        if retirada <= 0 or retirada % 10 != 0:
            print("Error: el importe debe ser múltiplo de 10")
#si la retirada es mayor que el saldo te da error y te dice que el saldo es insuficiente
        elif retirada > saldo:
            print("Error: saldo insuficiente.")
#de lo contrario hace el proceso de retirar. hago calculos y tambien calculo los billetes
        else:
            saldo = saldo - retirada
#cada retirada correcta suma una operacion
            operaciones = operaciones + 1
            billetes50 = retirada // 50
            resto = retirada % 50
            billetes20 = resto // 20
            resto = resto % 20
            billetes10 = resto // 10
            print("Billetes de 50:", billetes50)
            print("Billetes de 20:", billetes20)
            print("Billetes de 10:", billetes10)
#te dice que se ha realizado la retirada y te dice tu saldo
            print(f"Retirada realizada. Saldo: {saldo:.2f} €")

#si eliges la opcion tres te dice cual es tu saldo
    elif opcion == 3:
        print(f"Saldo: {saldo:.2f} €")

#si eliges la opcion 4 termina el proceso y te dice las operaciones y tu saldo final
    elif opcion == 4:
        print("Operaciones realizadas:", operaciones)
        print(f"Saldo final: {saldo:.2f} €")
#si metes una opcion que no esta te dice que no es valida
    else:
        print("Opción no válida")