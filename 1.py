#Funciones guia examen
 
 
 
autos = {
    'A001' : ['Toyota','Corolla',2010,5],
    'A002' : ['Ford', 'Ranger',2019,4],
    'A003' : ['Chevrolet', 'Spark',2022,4],
    'A004' : ['Suzuki', 'Aerio',2005,4],
    'A005' : ['Toyota','Yaris',2015,5],
    'A006' : ['Chevrolet', 'Impala',1950,1],
    'A007' : ['Chevrolet', 'Impala',1958,1],
}
operaciones = {
    'A001' : ['01-01-2024','12-12-2025'],
    'A002' : ['07-08-2024','12-10-2025'],
    'A003' : ['09-01-2025','Pendiente'],
    'A004' : ['24-03-2025','Pendiente'],
    'A005' : ['24-03-2024','24-07-2024'],
    'A006' : ['24-03-2024','24-09-2024'],
    'A007' : ['24-03-2024','24-09-2025'],
}
# Buscar los datos de un auto por codigo
def buscarAuto(dic, busca):
    if busca in dic:
        print(dic[busca])
    else:
        print("El codigo del auto no existe")
# car=input("Ingrese el codigo del auto a buscar: ")
# buscarAuto(autos,car)

# mostrar todos los autos

def mostarAutos(dic):
    for codigo, values in dic.items():
        print(f"{codigo}.- {values}")

# mostarAutos(autos)

# funcion para ingresar vehiculo


# mostarAutos(autos)

# creAuto(autos)
# print("-"*50)
# mostarAutos(autos)

# guia para el examen
# Ejercicio 1

def autos_vendidos_por_marca(dic, marca):
    total = 0
    for id_auto, datos in dic.items():
        if datos[0].lower() == marca.lower():
            if operaciones[id_auto][1] != 'Pendiente':
                total += 1
    print(f'El número total de autos vendidos de la marca {marca.upper()} es {total}')

# autos_vendidos_por_marca(autos,"Chevrolet" )

def busqueda_por_anio(anio_min, anio_max):
    elementos_encontrados = []
    
 
    for id_auto, datos in autos.items():
        marca = datos[0]
        modelo = datos[1]
        anio = datos[2]
        if anio_min <= anio <= anio_max:
            if operaciones[id_auto][1] != 'Pendiente':
                elementos_encontrados.append(f'{marca} {modelo} -- {id_auto}')
    
    if elementos_encontrados:
        elementos_encontrados.sort()
        print(elementos_encontrados)
    else:
        print('No se han encontrado elementos')
 
 
## MAIN
 
 
#test autos_vendidos_por_marca
#marca = input('Ingrese la marca a buscar: ')
#autos_vendidos_por_marca(marca)
 
 
#test busqueda_por_anio
 
def busquedaAnio(): 
    while True:
        try: 
            anio_inicio = int(input('Ingrese en año de inicio de la búsqueda: '))
            anio_termino = int(input('Ingrese en año de término de la búsqueda: '))
            busqueda_por_anio(anio_inicio,anio_termino)
            break
        except:
            print('Los años ingresados deben ser número enteros')

def funcionDemo(a, b, c):
    print(f"Hola {a}, usted tiene {b} {c}")

# funcionDemo("Link", 8, "caballos")

print(operaciones["A002"])

# ejercicio 3

def actualizar_fecha_venta(id_auto, nueva_fecha):
    if id_auto in operaciones:
        operaciones[id_auto][-1]=nueva_fecha
        return True
    else:
        return False

def actualizaFecha():
    while True:
        try:
            id=input("Ingrese el código a actualizar: ")
            fecha=input("Ingrese la fecha (dd-mm-yyyy): ")
            if actualizar_fecha_venta(id, fecha):
                print("Actualización realizada con éxito.")
            else:
                print("El valor no existe")
            next=input("¿Desea actualizar otro vehículo? (s/n): ")
            if next.lower()=="n":
                break
        except Exception as e:
            print("Valor inválido")

# actualizaFecha()

# ejercicio 4

def validaCodigo(c):
    if len(c)!=4:
        return True
    else:
        return False
def validaAnio(a):
    if a<1900:
        return True
    else:
        return False
def validaRanking(a):
    if a<1 or a>5:
        return True
    else:
        return False
    
# def validaString
def validaString(s):
    if s=="" or s==" ":
        return True
    else:
        return False


def creAuto(dic):
    codigo=input("Ingrese el codigo: ")
    if validaString(codigo) and validaCodigo(codigo):
        print("Dato inválido")
        return
    marca=input("Ingrese la marca: ")
    if validaString(marca):
        print("Dato inválido")
        return
    modelo=input("Ingrese el modelo: ")
    if validaString(modelo):
        print("Dato inválido")
        return
    anio=int(input("Ingrese el año: "))
    if validaAnio(anio):
        print("El año debe ser superior a 1900")
        return
    ranking=int(input("Ingrese el ranking: "))
    if validaRanking(ranking):
        print("El ranking debe estar entre 1 y 5")
        return
    fecha=input("Ingrese la fecha de venta (dd-mm-yyyy): ")
    if validaString(fecha):
        print("Dato inválido")
        return
    dic[codigo]=[marca,modelo,anio,ranking]
    operaciones[codigo]=[fecha, "Pendiente"]

def eliminar_auto(id_auto):
    if id_auto in autos:
        del autos[id_auto]
        del operaciones[id_auto]
        return True
    else:
        return False

def mainMenu():
    while True:
        try:
            print("=======Opciones=======")
            print("1.- Ingresar Auto")
            print("2.- Eliminar Auto")
            print("3.- Actualizar fecha de venta")
            print("4.- Autos vendidos por marca")
            print("5.- Búsqueda por año")
            print("6.- Mostrar autos")
            print("9.- Salir")
            op=int(input("Seleccione una opción: "))
            match op:
                case 1:
                    creAuto(autos)
                case 2:
                    id=input("Ingrese el ID a eliminar")
                    eliminar_auto(id)
                case 3:
                    actualizaFecha()
                case 4:
                    marca=input()
                    autos_vendidos_por_marca(marca, autos)
                case 5:
                    busquedaAnio()
                case 6:
                    mostarAutos()
        except:
            print("hol")

creAuto(autos)
mostarAutos(autos)