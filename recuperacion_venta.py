# Evaluacion de recuperacion FPY1101
#PROCESO calcula el descuento pedido
def calcular_descuento(subtotal):
    if subtotal>=50000:        
        descuento= subtotal*0.10
    else:
        descuento= 0

    return descuento

#SALIDA mostrar resultado de venta
def mostrar_resultado(nombre_producto, subtotal, descuento, total):
    print("producto:", nombre_producto)
    print("subtotal:", subtotal)
    print("descuento:", descuento)
    print("total a pagar:", total)

continuar= "s"

#PROCESO pedir el valor de las variables


while continuar== "s":
    #ENTRADA pedir nombre del producto
    nombre_producto= input("Ingrese el nombre del producto: ")

    while nombre_producto== "":
        print("el nombre no puede estar vacio")
        nombre_producto= input("Ingrese el nombre del producto: ")
    
    #Pedir precio
    while True:
        try:
            precio= float(input("Ingrese el precio del producto: "))

            if precio>0:
                break
            else:
                print("El precio debe ser mayor a 0")

        except ValueError:
            print("Error: el numero debe ser en decimales")
    
    #Pedir cantidad
    while True:
        try:
            cantidad_comprada= int(input("Ingrese la cantidad comprada: "))

            if cantidad_comprada>0:
                break
            else:
                print("La cantidad ingresada debe ser mayor a 0")
            
        except ValueError:
            print("Error: El numero ingresado debe ser entero")
        
    
    #PROCESO descuentos y valores finales

    subtotal = precio * cantidad_comprada
    descuento= calcular_descuento(subtotal)
    total= subtotal-descuento

    #SALIDA frases finales

    mostrar_resultado(nombre_producto, subtotal, descuento, total)

    continuar= input("\nDesea realizar otra compra(s/n): ")
#SALIDA FINAL  
print("Programa finalizado")

    
