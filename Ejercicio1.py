#Ismael Villatoro Elgaz
#Ejercicio 1: Consumo de un coche
#Escribe un programa que pida los kilometros recorridos, los litros consumidos y el precio del litro de combustible, y muestre, con dos decimales:

#primero pido los datos usando float
kilometros = float(input("Ingrese la cantidad de kilómetros: "))
litros = float(input("Ingrese la cantidad de litros: "))
precio = float(input("Ingrese el precio por litro (€): "))

#si los kilometros son cero o menos no se puede dividir, asi que muestro un error
if kilometros <= 0:
    print("Error: los kilómetros deben ser mayores que 0")
else:
    #aqui calculo el consumo y el coste total con calculos
    consumo_100km = litros / kilometros * 100
    coste_total = litros * precio

    #al final devuelvo los resultados con print y uso f para mostrar dos decimales
    print(f"Consumo:  {consumo_100km:.2f} litros cada 100 km")
    print(f"Coste del viaje: {coste_total:.2f} €")