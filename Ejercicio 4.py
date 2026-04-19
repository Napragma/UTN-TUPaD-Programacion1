#Ejercicio IV - ESCAPE ROOM
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

nombre = input("Agente: ")
while not nombre.isalpha():
    nombre = input("Solo letras: ")

jugando = True
while jugando == True:
    print(f"\nESTADO: Energía: {energia} - Tiempo: {tiempo} - Cerradura: {cerraduras_abiertas}")
    if alarma == True:
        print("¡Alarma activida")

    print("1-Forzar | 2-Hackear | 3-Descansar")
    opcion = input("Opción: ")
    while not opcion.isdigit():
        opcion = input("Solo números: ")

    if opcion == "1": #forzarceerra
        energia = energia - 20
        tiempo = tiempo - 2
        racha_forzar = racha_forzar + 1 

        if racha_forzar == 3:
            print("¡Alarma activida!")
            alarma = True
        else:
            if energia < 40:
                print("Riesgo alarma") #energia - 40
                num = input("1 al 3: ") #pedirnro
                while not num.isdigit(): num = input("Nro: ")
                if num == "3": alarma = True
            
            if alarma == False:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("¡Cerradura abierta!")

    elif opcion == "2": 
        energia = energia - 10
        tiempo = tiempo - 3
        racha_forzar = 0 

        for i in range(4):
            codigo_parcial = codigo_parcial + "A"
            print(f"Hackear panel {codigo_parcial}")
        
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Cerradura abierta.")
                        #descanso
    elif opcion == "3":
        energia = energia + 15
        if energia > 100:
            energia = 100
        tiempo = tiempo - 1
        racha_forzar = 0 

        if alarma == True: 
            energia = energia - 10
        print("Descanso")

    if energia <= 0 or tiempo <= 0:
        print("¡DERROTA! Te quedaste sin recursos")
        jugando = False
    elif alarma == True and tiempo <= 3:
        print("¡DERROTA! Se bloqueo la alarma.")
        jugando = False
    elif cerraduras_abiertas >= 3:
        print("¡VICTORIA!")
        jugando = False

print("Fin del juego")