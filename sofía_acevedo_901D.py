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
    return valor =

def validar_tipo():
    for 



def cupos_tipo(paquetes, oferta, tipo):
    for codigo in paquetes:


def busqueda_precio(paquetes, oferta, p_min, p_max):
    resultado = []
    for codigo in paquetes:
        minimo <= oferta <= p_maximo
    p_min = int(input("Ingrese monto mínimo: "))
    p_max = int(input("Ingrese monto máximo: "))

def buscar_codigo(diccionario, codigo):
    for codigo in paquetes:
        return True
    return False

def actualizar_precio(oferta, codigo, nuevo_precio):
    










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
        #código
    elif opcion == 2:
        #código
    elif opcion == 3:
        #código
    elif opcion == 4:
        #código
    elif opcion == 5:
        #código
    else:
        print("Gracias por usar el programa.")
        break

main()