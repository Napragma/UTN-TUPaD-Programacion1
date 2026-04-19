#Ejercicio - Escape Room "La arena del gladiador"
    
vida_gladiador = 100 
vida_enemigo = 100 
pociones_vida = 3 
dañobase_ataques = 15
dañobase_enemigo = 12 
turno_gladiador = True 

gladiador = input("Ingresa tu nombre Gladiador: ")
while not gladiador.isalpha():
    print("Error: Solo se permiten letras")
    gladiador = input("Ingresa tu nombre Gladiador: ")
    
while vida_gladiador > 0 and vida_enemigo > 0:
    print(f" Gladiador: {vida_gladiador}\n Hp Enemigo: {vida_enemigo}\n Posiones: {pociones_vida}")
    opcion = ""
    print(" Menú:\n 1)- Ataque pesado\n 2)- Rafaga veloz\n 3)- Curar")
    while not opcion.isdigit():
        opcion = input("Ingresar una opción: ")
        print("Error: Ingrese un número del 1 al 3")
        #Paso 3 Ataque pesado - opción 1
    if opcion == "1":
        if vida_enemigo < 20:
            print(f"¡Golpe Crítico!")
            vida_enemigo = vida_enemigo - (dañobase_ataques * 1.5)
        else:
            vida_enemigo = vida_enemigo - dañobase_ataques
        print(f"Atacaste al enemigo por {dañobase_ataques} puntos de daño!")
        #Ráfaga de golpes - opción 2    
    elif opcion == "2":
        print("Inicias una ráfaga de golpes")
        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print("Golpe conectado por 5 de daño")
            #Curar 
    elif opcion == "3":
        if pociones_vida > 0:
            vida_gladiador = vida_gladiador + 30
            pociones_vida = pociones_vida - 1
        else:
            pociones_vida == 0
            print("No quedan pociones")
            print("Es el turno de tu enemigo")
        #Turno enemigo
    if vida_enemigo > 0:
        vida_gladiador = vida_gladiador - dañobase_enemigo
        print("El enemigo te atacó por 12 puntos de daño")
    #Paso 4 - Fin del juego
if vida_gladiador > 0: 
    print (f"¡Victoria! {gladiador} has ganado la batalla")
else:    
    print (f"¡Derrota! has caido en batalla")

print("Fin del juego")