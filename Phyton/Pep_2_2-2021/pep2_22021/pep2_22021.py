# FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCIÓN DEL CURSO: 
# PROFESOR DE TEORÍA: 
# PROFESOR DE LABORATORIO: 
#
# AUTOR
# NOMBRE: Nicolas Torreblanca
# RUT:
# CARRERA: Ingenieria Civil Informatica 
# DESCRIPCION DE PROGRAMA

# Este programa busca resolver el problema que al servel se le produce en las
# elecciones con muchos Archivos

# Para ello, se busca primero que el usuario ingrese un numero en la consola
# Ese numero indicara la cantidad de mesas que se desean procesar

# Luego, para procesar cada mesa habran 2 casos posibles

# Si la comuna de la mesa ya se encuentra registrada, se sumaran los votos a los candidatos
# Si no esta registrada, se agregara la comuna al registro, ademas de que se guardaran los votos

# Para ambos casos se revisara si la mesa esta cuadrada o descuadrada

# Luego, cuando se hayan procesado todas las mesas
# Se entregara de salida un Archivo txt con los resultados obtenidos en cada comuna
# Que fue procesada.

#############################################################################################

#Bloque de Funciones

#Funcion LeerArchivo
#Entrada  : String
#Salida   : Lista
#Funcion  : Se lee un archivo, y se escribe su contenido en una lista


def leerArchivo(nombreArchivo):

    #Se abre el archivo con el parametro encoding para evitar errores
    
    archivo = open(nombreArchivo,'r',encoding='utf-8')
    lista = []
    for linea in archivo:
        lista.append(linea)
    archivo.close()
    return lista

############################################################################

#Funcion Sumar Votos

#Entrada  :  Lista x Lista x Lista x Entero
#Salida   :  Booleano
#Funcion  :  Funcion que permite actualizar la cantidad de votos de una comuna

#Posee un booleano para indicar si la mesa esta cuadrada o no
#True para descuadrada y False para mesa cuadrada

def sumarVotos(listaArchivo,listaCandidatos,listaVotos,sufragiosEmitidos):
    i = 0
    cantidadVotos = 0
    
    for linea in listaArchivo:
        if i != 0:
         candidato    = linea.split(',')
         candidato[1] = int(candidato[1].strip())
         listaVotos[i-1] = listaVotos[i-1] + candidato[1]
         cantidadVotos = candidato[1] + cantidadVotos
        i = i+1
        
    if cantidadVotos != sufragiosEmitidos:
        return True
    
    return False

############################################################################

#Funcion obtener Candidatos

#Entrada  : Lista X Lista X Lista X Entero
#Salida   : Booleano
#Funcion  : Permite escribir los candidatos en una comuna con sus respectivos votos

#Posee un booleano para indicar si la mesa esta cuadrada o no
#True para descuadrada y False para mesa cuadrada
    

def obtenerCandidatos(listaArchivo,listaCandidatos,listaVotos,sufragiosEmitidos):
    i = 1
    cantidadVotos = 0
    
    for linea in listaArchivo:
        if i != 1:
         candidato    = linea.split(',')
         candidato[1] = candidato[1].strip()
         listaCandidatos.append(candidato[0])
         listaVotos.append(int(candidato[1]))
         cantidadVotos = int(candidato[1]) + cantidadVotos
        i = i+1
        
    if cantidadVotos != sufragiosEmitidos:
        return True
    
    return False

############################################################################


#Funcion Procesar Mesa
#Entrada  : Lista x Lista de Listas x Lista de Listas x Lista de Listas x Lista x Lista
#Salida   : Booleano
#Funcion  : Funcion que permite procesar lo leido de un archivo Mesa.

def procesarMesa(listaComunas,matrizCandidatos,matrizMesasDesc,matrizVotos,listaArchivo,mesasContadas):

    lugar = listaArchivo[0].split(',')
    lugar[3] = lugar[3].strip()

    i = 0
    mesasDesc = []
    listaCandidatos = []
    listaVotos = []
    comuna_Leida= 0


    #Se hace un ciclo en primer lugar, para verificar si la comuna se encuentra en las que se han leido

    while(i < len(listaComunas)):

        #Si esta, se actualizan sus votos

        if lugar[0] == listaComunas[i]:

           bandera = sumarVotos(listaArchivo,matrizCandidatos[0],matrizVotos[i],int(lugar[2]))

           mesasContadas[i] = mesasContadas[i] + 1
        
           comuna_Leida = 1
           
           if bandera:
               matrizMesasDesc[i].append(lugar[1])

        i = i+1

    #Si la comuna no esta, se agrega a la lista de comunas
    

    if comuna_Leida == 0:
        
        listaComunas.append(lugar[0])

        bandera = obtenerCandidatos(listaArchivo,listaCandidatos,listaVotos,int(lugar[2]))

        if bandera :
                mesasDesc.append(lugar[1])

        if(len(listaComunas) == 1):
            matrizCandidatos.append(listaCandidatos)

        mesasContadas.append(int(1))

        matrizVotos.append(listaVotos)
        matrizMesasDesc.append(mesasDesc)
        

    
    return True


############################################################################


#Funcion Procesar Comuna

#Entrada  : Lista x Lista x Lista x Lista
#Salida   : String
#Funcion  : Procesa todos los elementos necesarios para generar un string que sera escrito en el archivo de salida


def procesarComuna(listaCandidatos,listaVotos,listaMesasDesc,mesasContadas):

    cadena = ""
    
    asteriscos = "####################\n"

    porcentajes = calcularPorcentaje(listaVotos)

    cadena = cadena + asteriscos + "GENERAL\n" + asteriscos + "MESAS ESCRUTADAS \n"

    cuadradas = mesasContadas - len(listaMesasDesc)

    cadena  = cadena + "CORRECTAS: " + str(cuadradas) + "\n" + "DESCUADRADAS: " + str(len(listaMesasDesc)) + "\n"

    cadena = cadena + asteriscos + "RESULTADOS PARCIALES\n" + asteriscos

    i = 0

    while(i < len(listaVotos)):

        cadena = cadena + listaCandidatos[i] + "," + str(listaVotos[i])+","+porcentajes[i]+"\n"
        i = i+1

    cadena = cadena + asteriscos + "MESAS DESCUADRADAS\n" + asteriscos

    j = 0

    while(j < len(listaMesasDesc)):

        cadena = cadena + listaMesasDesc[j] + "\n"
        j = j+1

    return cadena   


#Funcion calcular Porcentaje

#Entrada  : Lista
#Salida   : Lista
#Funcion  : Permite calcular el porcentaje que obtuvo cada candidato en la eleccion

############################################################################

def calcularPorcentaje(listaVotos):

    i = 0
    totalVotos = 0
    lista_Porcentajes = []

    #Primero se calcula la cantidad total de votos escrutados    
        
    while(i < len(listaVotos)):

        totalVotos = totalVotos + listaVotos[i]
        i = i+1

    j = 0


    while(j < len(listaVotos)):

        #Luego se obtiene el porcentaje

        
        porcentaje = (listaVotos[j]/totalVotos)*100


        # Se procesa para generar un porcentaje de 2 decimales
        # Este es el caso para los mayores al 10 %        

        if porcentaje > 10:

            k = 0

            apoyo = ""

            aux = str(porcentaje)

            lista_aux = list(aux)

            for a in lista_aux:

                if k < 5 :

                    apoyo = apoyo + lista_aux[k]

                k = k+1

        #Este es el caso para los menores al 10%                            

        else :

            k = 0

            apoyo = ""

            aux = str(porcentaje)

            lista_aux = list(aux)

            for a in lista_aux:

                if k < 4 :

                    apoyo = apoyo + lista_aux[k]

                k = k+1

        apoyo = apoyo + "%"
            
        lista_Porcentajes.append(apoyo)

        j= j+1

    return lista_Porcentajes

############################################################################
    
#Funcion Escribir Archivo

#Entrada  : String x Lista
#Salida   : Booleano
#Funcion  : Escribe el contenido de una lista en un archivo que tiene de nombre el string de entrada
def escribirArchivo(nombreArchivo,listaArchivo):

    archivo = open(nombreArchivo,'w')

    i = 0
    while(i<len(listaArchivo)):
        archivo.write(listaArchivo[i])
        i = i + 1

    archivo.close()    

    return True    


############################################################################

#Bloque Principal

#Entradas

#Se solicita por consola el numero de mesas a leer

mesas = int(input("Ingrese la cantidad de mesas para procesar: "))

#Procesamiento

#Se crean listas Vacias

listaCandidatos = []
matriz_MesasDesc = []
matriz_Votos = []
lista_Comunas=[]
mesasContadas = []

i = 0
while(i < mesas):

    #Para cada mesa se genera un string
    #Ese string permite leer el archivo la respectiva mesa    

    parteDer = "mesa-"
    parteIzq = ".txt"

    i = i+1
    parteMedia = str(i)

    nombreArchivo = parteDer + parteMedia + parteIzq

    #Se lee el archivo y se procesa lo que se obtiene de el    

    listaArchivo = leerArchivo(nombreArchivo)
    
    procesarMesa(lista_Comunas,listaCandidatos,matriz_MesasDesc ,matriz_Votos,listaArchivo,mesasContadas)


#Salidas
#La recopilacion de cada comuna es escrita en un archivo por separado

j = 0

while(j < len(lista_Comunas)):

    #Primero se produce el string    

    cadena = procesarComuna(listaCandidatos[0],matriz_Votos[j],matriz_MesasDesc[j],mesasContadas[j])

    #Luego se escribe el archivo    

    escribirArchivo(lista_Comunas[j]+".txt",cadena)

    j = j+1
