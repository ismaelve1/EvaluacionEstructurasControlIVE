#Ismael Villatoro Elgaz
#Ejercicio 2: Gastos de envío
#Una tienda en línea cobra 4,95 € de gastos de envío, salvo en dos casos en los que el envío es gratis: si el cliente es premium o si la compra es de 50 € o más. Escribe un programa que pida el importe de la compra y si el cliente es premium (S/N), y muestre los gastos de envío y el total a pagar.
#Si el importe es negativo o la respuesta no es S o N, debe mostrar un mensaje de error.

#pido el importe y si es premium o no y leo la respuesta. uso float para los numeros e input para texto
importe = float(input("Importe de la compra (€): "))
premium = input("¿Es cliente premium? (S/N): ")

#si el importe es menos o cero no es valido
if importe <= 0:
    print("Error: el importe no es válido")
#si la respuesta no es ni S ni N (mayuscula o minuscula) tambien es un error
elif premium != "S" and premium != "s" and premium != "N" and premium != "n":
    print("Error: la respuesta debe ser S o N")
else:
    #guardo el envio en una variable: si es premium o el importe es 50 o mas es gratis (0), si no son 4.95
    if importe >= 50 or premium == "s" or premium == "S":
        envio = 0
    else:
        envio = 4.95
    #muestro los gastos de envio y el total a pagar con dos decimales
    print(f"Gastos de envío: {envio:.2f} €")
    print(f"Total a pagar: {importe + envio:.2f} €")