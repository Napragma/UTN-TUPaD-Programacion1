#Ejercicio 1 - Caja Kiosco
nombre = input("Cliente: ").strip()

while nombre == "" or not nombre.isalpha():
    print ("Error: Ingrese un nombre válido (solo letras): ")
    nombre = input ("Cliente: ").strip()

#Cantidad de productos a comprar
cant_1 = input("Ingresa la cantidad de productos: ").strip()

while not cant_1.isdigit() or int(cant_1) == 0: 
    print("Error: por favor ingrese un número positivo mayor a 0")
    cant_1 = input("Ingresa la cantidad de productos: ").strip()

cant_int = int(cant_1)

totaldesc = 0
totalsin = 0

#Pedir el precio

for i in range (1, cant_int + 1):
    precio = input(f" Producto {i}  Precio: $").strip()

    #validar
    while not precio.isdigit() or int(precio) == 0:
        print("Incorrecto: El precio debe ser un número entero positivo")
        precio = input(f" Producto {i}  Precio: $").strip()

    precio_int = int(precio)

    #descuento
    descuento = input("Tiene descuento (s/n): ").strip().lower()

    while descuento != 's' and descuento != 'n':
        print("Error: Ingresa solo 's' para sí y 'n' para no")
        descuento = input("Tiene descuento (s/n): ").strip().lower()


    #aplicar porcentaje
    totalsin += precio_int

    if descuento == 's': 
        preciofinal = precio_int * 0.90
    else:
        preciofinal = precio_int
        print("Este producto no tiene descuento")

    totaldesc += preciofinal

ahorro = totalsin - totaldesc
promedio = totaldesc/cant_int  

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cant_int}")
print(f"Total sin descuentos: ${totalsin:.2f}")
print(f"Total con descuentos: ${totaldesc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


