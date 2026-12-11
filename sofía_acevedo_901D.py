paquetes = {
    'TW001': ['Caribe Express', 'relax', 7, True, False, 'Santiago'],
    'TW002': ['Aventura Patagonia', 'aventura', 10, False, True, 'Puerto Montt'],
    'TW003': ['Europa Cultural', 'cultural', 15, True, True, 'Santiago'],
    'TW004': ['Altiplano Trek', 'aventura', 8, False, True, 'Arica'],
    'TW005': ['Playa Relax', 'relax', 5, True, False, 'La serena'],
    'TW006': ['Santiago Histórico', 'cultural', 3, False, True, 'Santago'],

}

oferta = {
    'TW001': [850000, 20],
    'TW002': [620000, 12],
    'TW003': [2990000, 0],
    'TW004': [480000, 8],
    'TW005': [390000, 15],
    'TW006': [180000, 25],

}

def leer_opcion ():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if 1 <= opcion <= 6:
                return opcion
        except ValueError:
            print("Debe seleccionar una opción válida.") 


def validar_texto(texto):
    return texto.strip() != " " 

def validar_sn(valor):
    return valor == "s" or valor == "n"

def validar_tipo(): #REVISAR
    for codigo in paquetes:
        return True
    return False



def cupos_tipo(paquetes, oferta, tipo):
    for cupos in paquetes:
        
        total += cupos



def busqueda_precio(paquetes, oferta, p_min, p_max):
    resultado = []
    for codigo in paquetes:
        if p_min <= oferta <= p_max >
        resultado.appnd(codigo)
    resultado
    if len (resultado == 0):

    for resultado in resultado:
        print resultado

    if buscar_codigo:

    

def buscar_codigo(diccionario, codigo):
    for codigo in paquetes:
        return True
    return False

def actualizar_precio(oferta, codigo, nuevo_precio):
    buscar.strip()
    if codigo == True:
        print("Precio actualizado.")
        return True
    










while True:
    print("============== MENÚ PRINCIPAL ==============")
    print("1. Cupos por tipo de paquete.")
    print("2. Busqueda de paquetes por rango de precio.")
    print("3. Actualizar precio de paquete.")
    print("4. Agregar paquete.")
    print("5. Eliminar paquete.")
    print("6. Salir.")

    opcion = leer_opcion()
    if opcion == 1:
        "codigo"
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese monto mínimo: "))
                p_max = int(input("Ingrese monto máximo: "))
                if 0 <= p_min <= p_max
                print("Rango inválido.")
                break
            except ValueError:
                print("Debe ingresar un valor entero.")
    elif opcion == 3:
        while seguir == "s":
            codigo = input("codigo: ").strip().upper()
            try:
                precio = int(input("Nuevo precio: "))
                if precio <= 0:
                    print("inv")
                elif actualizar_precio():
                    print
                else:
                    print()
            except ValueError:
                print("Ingrese un número entero.")

                seguir = input("Actualizar otro: ").strip()
                while not validar_sn():
                    seguir = input("Ingrese (s/n): ")

    elif opcion == 4:
        codigo = input("código: ").strip().upper() #REVISAR
        if not validar_texto ("codigo") or buscar_codigo():
            print ("Código inválido o duplicado.")
            continue

        nombre = input("nombre: ").strip()
        if not validar_texto ("nombre"):
            print("Nombre inválido: ", nombre)
            continue

        tipo = input("tipo: "). #REVISAR
        if not validar_tipo ("tipo"):
            print

        duracion_dias = int(input("Ingrese cantidad de días: "))
        if not validar_duracion_dias("duracion_dias"): #generar def
            print

        duracion_vuelo = input("Ingrese (s/n): ")
        if not validar_sn (duracion_vuelo):
            print("Ingrese 's' o 'n'.")
            continue

        incluye_guia = input("Ingrese (s/n): ")
        if not validar_sn (incluye_guia):
            print("Ingrese 's' o 'n'.")
            continue

        ciudad_base = input("Ingrese ciudad base: ").strip()
        if not validar_texto (ciudad_base):
            print("Ingrese ciudad base.")
            continue

        precio = int(input("Ingrese número mayor a cero: "))
        if not 

        cupos = int(input("Ingrese cantidad de cupos: "))

    try:
        precio = int(input("precio: "))
        unidades = int(input("unidades: "))
    except ValueError:
        print("Debe ingresar un valor entero")
    if precio <= precio or unidades < 0:
        print("")
        continue
    actualizar_precio(oferta, codigo, nuevo_precio)

    

    elif opcion == 5:
        #código
    else:
        print("Gracias por usar el programa.")
        break
