#Ismael Villatoro Elgaz
#Ejercicio 4: Tempreaturas de la semana
#Escribe un programa que pida la temperatura de cada uno de los 7 días de la semana y muestre:
#La temperatura media, con dos decimales.
#La temperatura máxima y el día (del 1 al 7) en que se dio. Si se repite, el primer día en que aparece.
#Cuántos días ha habido temperaturas bajo cero.
#Un mensaje según la media: Semana fría (menos de 10 ºC), Semana templada (de 10 a menos de 25 ºC) o Semana calurosa (25 ºC o más).

#primero declaro las variables: la suma para la media, los dias bajo cero y la maxima con su dia
suma = 0
bajo_cero = 0
maxima = 0
dia_maxima = 0

#uso un for para pedir la temperatura de los 7 dias
for dia in range(1, 8):
    temperatura = float(input(f"Temperatura del día {dia} (ºC): "))
#voy sumando cada temperatura para sacar la media al final
    suma = suma + temperatura
#si la temperatura es menor que cero sumo uno a los dias bajo cero
    if temperatura < 0:
        bajo_cero = bajo_cero + 1
#el primer dia es la maxima de momento. despues solo cambia si la temperatura es mayor (con > se queda el primer dia si se repite)
    if dia == 1 or temperatura > maxima:
        maxima = temperatura
        dia_maxima = dia

#calculo la media dividiendo entre 7
media = suma / 7

#muestro los resultados con dos decimales
print(f"Temperatura media: {media:.2f} ºC")
print(f"Temperatura máxima: {maxima} ºC el día {dia_maxima}")
print(f"Días bajo cero: {bajo_cero}")

#mensaje segun la media
if media < 10:
    print("Semana fría")
elif media < 25:
    print("Semana templada")
else:
    print("Semana calurosa")