#Ismael Villatoro Elgaz
#Ejercicio 3: Contraseña con tres intentos
#Escribe un programa que pida una contraseña hasta que sea correcta (la contraseña es python2026), con un máximo de 3 intentos:
#Si es incorrecta, debe indicar cuántos intentos quedan.
#Si se acierta, debe mostrar «Acceso concedido» y en cuántos intentos.
#Si se agotan los intentos, debe mostrar «Cuenta bloqueada».

#primero declaro las variables
contrasena = "python2026"
intentos = 0
acertada = False

#uso un while para que mientras que los intentos sean menos que tres y no hayas acertado que te siga pidiendo la contraseña
while intentos < 3 and acertada == False:
    clave = input("Contraseña: ")
#aqui cada vez que intentas meter la contraseña se suma un uso de un intento
    intentos = intentos + 1
#si la clave que has metido es la misma que la de la variable del principio entonces la has metido bien y acertada se vuelve true porque la has acertado
    if clave == contrasena:
        acertada = True
#si escribes mal la contraseña te dice que la tienes mal y te muestra cuantos intentos te quedan
    else:
        print("Contraseña incorrecta. Te quedan", 3 - intentos, "intentos.")

#si esta acertada te lo dice y tambien te dice en cuantos intentos lo has hecho. con el else te dice que la cuenta esta bloqueada
if acertada:
    print("Acceso concedido en", 3 - intentos, "intentos.")
else:
    print("Cuenta bloqueada.")