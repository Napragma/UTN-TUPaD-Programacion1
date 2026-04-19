#Ejercicio 3 Agenda de turnos

nombre_op = input("Ingresar nombre del operador: ")
while not nombre_op.isalpha():
    nombre_op = input("Error: Ingresar solo letras: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print("Menú")
    print("1 - Reservar turno")
    print("2 - Cancelar turno (por nombre)")
    print("3 - Ver agenda del día")
    print("4 - Ver resumen general")
    print("5 - Cerrar ventana")
    opcion = input("Ingresar una opción: ")

    while not opcion.isdigit():
        print("Error: Ingrese un número del 1 al 5.")
        opcion = input("Ingresar una opción: ")
            
    #Reservar turno
    if opcion == "1":
        dia = input("Ingresar: 1=Lunes o 2=Martes: ")
        while not dia.isdigit():
            dia = input("Error. Ingrese solo número: ")

        paciente = input("Ingresar nombre del paciente: ")
        while not paciente.isalpha():
            paciente = input("Error: El nombre solo debe incluir letras: ")
                    
                #verificar si esta libre
        if dia == "1": 
            if lunes1 == paciente or lunes2 == paciente or lunes3 == paciente or lunes4 == paciente:
                print("Error: El paciente ya tiene turno este día")
            elif lunes1 == "":
                lunes1 = paciente
                print("Reservado para Lunes 1")
            elif lunes2 == "":
                lunes2 = paciente
                print("Reservado para Lunes 2")
            elif lunes3 == "":
                lunes3 = paciente
                print("Reservado para Lunes 3")
            elif lunes4 == "":
                lunes4 = paciente
                print("Reservado para Lunes 4")
            else:
                print("No hay turno disponible")
            
        if dia == "2": 
            if martes1 == paciente or martes2 == paciente or martes3 == paciente:
                print("Error: El paciente ya tiene turno este día")
            elif martes1 == "":
                martes1 = paciente
                print("Reservado para Martes 1")
            elif martes2 == "":
                martes2 = paciente
                print("Reservado para Martes 2")
            elif martes3 == "":
                martes3 = paciente
                print("Reservado para Martes 3")
            else:
                print("No hay turno disponible")
                
        #cancelar
    if opcion == "2":
        dia = input("Ingresar: 1=Lunes o 2=Martes: ")
        while not dia.isdigit():
            dia = input("Error: Ingrese solo número (1 o 2): ")

        paciente = input("Ingresar nombre del paciente: ")
        while not paciente.isalpha():
            paciente = input("Error: El nombre solo debe incluir letras: ")

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                print("Turno cancelado.")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Turno cancelado.")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Turno cancelado.")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Turno cancelado.")        
            else:
                print("Paciente no encontrado.")
        if dia == "2":
            if martes1 == paciente:
                martes1 = ""
                print("Turno cancelado.")
            elif martes2 == paciente:
                martes2 = ""
                print("Turno cancelado.")
            elif martes3 == paciente:
                martes3 = ""
                print("Turno cancelado.")        
            else:
                print("Paciente no encontrado.")
            
        #Ver agenda
    if opcion == "3":
        dia = input("Ingresar: 1=Lunes o 2=Martes: ")
        while not dia.isdigit():
            dia = input("Error. Ingrese solo el número del día (1 o 2): ")
        if dia == "1":    
            if lunes1 == "":
                turno = "Libre"
            else:
                turno = lunes1
            print(f"Turno 1: {turno}")
            if lunes2 == "":
                turno = "Libre"
            else:
                turno = lunes2
            print(f"Turno 2: {turno}")
            if lunes3 == "":
                turno = "Libre"
            else:
                turno = lunes3
            print(f"Turno 3: {turno}")
            if lunes4 == "":
                turno = "Libre"
            else:
                turno = lunes4
            print(f"Turno 4: {turno}")
        
        if dia == "2":
            if martes1 == "":
                turno = "Libre"
            else:
                turno = martes1
            print(f"Turno 1: {turno}")
            if martes2 == "":
                turno = "Libre"
            else:
                turno = martes2
            print(f"Turno 2: {turno}")
            if martes3 == "":
                turno = "Libre"
            else:
                turno = martes3
            print(f"Turno 3: {turno}")
    
            #Resumen general
    if opcion == "4":

        ocupados_lun = 0
        ocupados_mar = 0

        if lunes1 != "": 
            ocupados_lun = ocupados_lun + 1
        if lunes2 != "": 
            ocupados_lun = ocupados_lun + 1
        if lunes3 != "": 
            ocupados_lun = ocupados_lun + 1
        if lunes4 != "": 
            ocupados_lun = ocupados_lun + 1

        if martes1 != "":
            ocupados_mar = ocupados_mar + 1
        if martes2 != "":
            ocupados_mar = ocupados_mar + 1
        if martes3 != "":
            ocupados_mar = ocupados_mar + 1

        libres_lun = 4 - ocupados_lun
        libres_mar = 3 - ocupados_mar

        #Mostrar los totales
        print("Disponibilidad de Lunes:")
        print(f"Ocupados: {ocupados_lun}")
        print(f"Disponibles: {libres_lun}")
        
        print("Disponibilidad de Martes:")
        print(f"Ocupados: {ocupados_mar}")
        print(f"Disponibles: {libres_mar}")

        # cual tiene mas
        if ocupados_lun > ocupados_mar:
            print("El día con más turnos es el Lunes")
        
        if ocupados_mar > ocupados_lun:
            print("El día con más turnos es el Martes")
            
        if ocupados_lun == ocupados_mar:
            print("Empate: ambos días tienen la misma cantidad.")

print("Cerrando ventana")
    