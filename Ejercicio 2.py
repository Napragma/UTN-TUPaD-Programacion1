#Ejercicio2 - Acceso al campus y menú seguro

#Definir credenciales

entrada_usuario = "alumno"
clave = "python123"

#Intentos
intento = 0
acceso = False

while intento < 3:
    intento += 1
    print(f"Intento {intento}/3 ")

    usuario = input("Usuario: ") 
    contraseña = input("Clave: ")

    if usuario == entrada_usuario and contraseña == clave:
        print("Acceso válido")
        acceso = True
        break
    else:
        print("Credenciales inválidas")

if not acceso:
    print("Cuenta bloqueada")
else:
    opcion = ""
        #menu
    while opcion != "4":
        print("Menú")
        print("1 - Estado de inscripción")
        print("2 - Cambiar la clave")
        print("3 - Mensaje motivacional")
        print("4 - Salir")

        opcion = input("Opción: ")

        if not opcion.isdigit():
            print("Error: Ingrese un número válido")
        else:

            if int(opcion) < 1 or int(opcion) > 4:
                print("Error: opción fuera de rango")

            elif opcion == "1":
                print("Estado: Inscripto")

            elif opcion == "2":
                nueva = input("Nueva clave (mínimo 6 caracteres): ")

                #cambio de contraseña - uso de len
                if len(nueva) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirmacion = input("Confirme la nueva clave: ")
                    if nueva == confirmacion:
                        clave = nueva
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: las claves no coinciden.")
            elif opcion == "3":
                print("La clave del éxito es la suma de pequeños esfuerzos diarios.")
    print("Salir")
            