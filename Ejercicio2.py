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
#si es premium o el importe es mayor a 50 el envio es gratis
elif importe >= 50 or premium == "s" or premium == "S":
    print("Envío gratis")
else:
    print("Gastos de envío: 4.95 €")