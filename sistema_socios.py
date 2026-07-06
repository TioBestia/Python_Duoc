socios=[]
opc=0
def menu_principal():
    print("==== MENÚ PRINCIPAL ====")
    print("1. Agregar socio.")
    print("2. Buscar socio.")
    print("3.Eliminar socio.")
    print("4.Actualizar estado de socios.")
    print("5. Mostrar socios.")
    print("6. Salir.")
    print("="*30)
    pass

def leer_opcion():
    try:
        opc= int(input("Seleccione una opción (1-6): "))
        if opc >=1 and opc <=6:
            return opc
        else: 
            print("Ingresa una opcion valida! (1-6)")

    except ValueError:
        print("Error: Debe ingresar solo numeros enteros.")

def validar_nombre_socio(nombre_socio):
    if nombre_socio != "" and nombre_socio != " ":
        return True
    else:
        return False
    
def validar_clases(clases):
    if clases >=0:
        return True
    else:
        return False
    
def validar_mensualidad(mensualidad):
    if mensualidad >=0:
        return True
    else:
        return False

def agregar_socio(socios):
    while True:
        nombre_socio= input("Ingrese el nombre del socio: ")
        if validar_nombre_socio(nombre_socio)== True:
            break
        else:
            print("Ingrese un nombre valido!")
    while True:
        try:
            clases= int(input("Ingrese clases a registrar: "))
            if validar_clases(clases)== True:
                break
            else:
                print("Error: Las clases deben ser mayor o igual a 0.")
        except ValueError:
            print("Error: Ingrese un numero entero!")

    while True:
        try:
            mensualidad=float(input("Ingrese el precio de la mensualidad: "))
            if validar_mensualidad(mensualidad)== True:
                break
            else:
                print("Ingrese un valor mayor a 0.")
        except ValueError:
            print("Error: Ingrese un valor valido mayor a 0 y en números!")
    
    nuevo_socio= {"nombre": nombre_socio,
                  "clases": clases,
                  "mensualidad": mensualidad,
                  "estado": False                 
    }
    socios.append(nuevo_socio)
    print("Socio ingresado exitosamente!!")

def buscar_socio(socios, nombre_socio):
    for i in range(len(socios)):
        if socios[i]["nombre"] == nombre_socio:
            return i
    return -1

def eliminar_socio(socios):
    socio= input("Ingrese el socio a eliminar: ")
    posicion= buscar_socio(socios, socio)
    if posicion == -1:
        print(f"El socio: {socio} no se encuentra registrado.")
    else:
        del socios[posicion]
        print(f"Se ha eliminado el socio: {socio}")

def actualizar_estado_socios(socios):
    for i in socios:
        if i["clases"] > 0:
            i["estado"]=True
        else:
            i["estado"]=False        
        
def mostrar_socios(socios):
    actualizar_estado_socios(socios)
    print("=== LISTA DE SOCIOS ===")
    if len(socios)==0:
        print("No hay socios registrados aún.")
    else:
        for i in socios:
            if i["estado"]== True:
                estado="ACTIVO"
            else:
                estado="INACTIVO"

            print(f"Nombre: {i["nombre"]}")
            print(f"Clases disponibles: {i["clases"]}")
            print(f"Mensualidad: {i["mensualidad"]}")
            print(f"Estado: {estado}")
            print("*"*30)

while opc != 6:
    menu_principal()
    opcion=leer_opcion()

    match opcion:

        case 1:
            agregar_socio(socios)

        case 2:
            nombre_socio= input("Ingrese el nombre del socio a buscar: ")
            posicion= buscar_socio(socios, nombre_socio)
            if posicion!= -1:
                print(f"Socio en la posicion: {posicion}")
            else:
                print(f"No existe el socio: ({nombre_socio}) en nuestra base de datos.")

        case 3:
            eliminar_socio(socios)

        case 4:
            actualizar_estado_socios(socios)
            print("Estado de disponibilidad actualizado correctamente.")

        case 5:
            mostrar_socios(socios)

        case 6:
            print("«Gracias por preferirnos. ¡Nos vemos pronto!»")
            break

        case _:
            print("opcion invalida")
            