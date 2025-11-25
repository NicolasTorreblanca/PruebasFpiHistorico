# FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA
# SECCIÓN DEL CURSO: 0-G-3
# PROFESOR DE TEORÍA: AILEEN ESPARZA
# PROFESOR DE LABORATORIO: JULIO FUENTEALBA
#
# AUTOR
# NOMBRE: Bastian Alejandro Arias Cerda
# RUT: 20.590.349-6
# CARRERA: Ingeniería Civil en Industrias
# DESCRIPCIÓN DEL PROGRAMA : Programa que permite Encontrar el camino en un laberinto


#///////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////

#Bloque de Funciones


#Funcion    : LeerArchivo
#
#Entradas   : String
#Salidas    : lista de Strings
#Descripcion: Permite leer el contenido de un archivo


def leerArchivo(nombreArchivo):
    archivo = open(nombreArchivo,'r')
    lista = []
    for linea in archivo:
        lista.append(linea)
    archivo.close()
    return lista

#Funcion    : EscribirArchivo
#
#Entradas   : 2 Strings
#Salidas    : Booleano
#Descripcion: Permite Escribir un archivo con el contenido que recibe.


def escribirArchivo(nombreArchivo,contenido):

    archivo = open(nombreArchivo,'w')

    i = 0
    archivo.write(contenido)

    archivo.close()
    
    return True

#///////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////


#Funcion    : CrearLaberinto
#
#Entradas   : Una lista de Strings  
#Salidas    : Una matriz N x M con el laberinto
#Descripcion: Permite a partir del archivo leido crear una matriz de caracteres

def crearLaberinto(listaArchivo):
    largo = len(listaArchivo)
    i = 0
    laberinto = []
    
    while(i < largo):
        j = 0
        listaAux    = []
        listaApoyo  = []
        listaAux    = listaArchivo[i].strip()
        listaAux    = list(listaArchivo[i])
        while(j < len(listaAux)-1):
            listaApoyo.append(listaAux[j])
            j  =  j+1
        laberinto.append(listaApoyo)    
        i = i+1

    return laberinto

#///////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////

#Funciones  : RevisarLado
#
#Entradas   : Una fila o columna del laberinto 
#Salidas    : El contenido de la direccion o "False" si se sale del index de la lista
#Descripcion: Funciones que permiten revisar arriba, abajo, derecha e izquierda


def revisarIzq(filaLaberinto,j):
    if j > 0:
        return filaLaberinto[j-1]
    else :
        return False


def revisarDer(filaLaberinto,j):
    if j+1 < len(filaLaberinto):
        return filaLaberinto[j+1]
    else :
        return False

def revisarArriba(laberinto,i,j):
    if i > 0 :
        return laberinto[i-1][j]
    else :
        return False
    
def revisarAbajo(laberinto,i,j):
    if i+1 < len(laberinto):
        return laberinto[i+1][j]
    else :
        return False

#///////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////



#Funcion    : Contar
#
#Entradas   : Una lista y un Elemento
#Salidas    : Entero
#Descripcion: Funcion que permite contar la cantidad de veces que aparece un elemento en una lista   
    
def contar(lista,elemento):
    i = 0
    apariciones = 0
    while(i<len(lista)):
        if lista[i] == elemento:
            apariciones = apariciones + 1
        i = i+1
    return apariciones 


#Funcion    : Mayor
#
#Entradas   : Una lista
#Salidas    : Entero
#Descripcion: Permite encontrar el entero de mayor valor en una lista

def mayor(lista):

    mayor = lista[0]
    for numero in lista:
        if numero > mayor:
            mayor = numero
    return mayor

#Funcion    : modaFilas
#
#Entradas   : Lista
#Salidas    : Entero 
#Descripcion: Permite indicar cual es el entero que mas se repite en la lista
    
def modaFilas(lista):

    repeticiones = 0
    
    for numero in lista:                                                                              
        apariciones = contar(lista,numero)
        if apariciones > repeticiones:                                                       
            repeticiones = apariciones                                                       
                                                                                         
    modas = []                                                                               
    for numero in lista:                                                                              
        apariciones = contar(lista,numero)                                                        
        if apariciones == repeticiones and numero not in modas:                                   
            modas.append(numero)
    return mayor(modas)

#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////


#Funcion    : errorFilas
#
#Entradas   : Una matriz N x M 
#Salidas    : Una lista de enteros
#Descripcion: Permite detectar las irregularidades en el largo de las filas

def errorFilas(laberinto):

    i = 0
    largos  = []
    errores = []

    while(i<len(laberinto)):
        largos.append(len(laberinto[i]))
        i = i+1

    estandar = modaFilas(largos)

#Se reinicia el contador
#Se realiza una segunda iteracion
    
    i = 0
    while(i < len(laberinto)):
        if len(laberinto[i]) != estandar :
            errores.append(i)
        i = i+1

    return errores
    
#///////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////

#Funcion    : revisionEntradaySalida
#
#Entradas   : Una matriz N x M y enteros j e i
#Salidas    : Booleano
#Descripcion: Permite determinar si una Entrada o salida se ubica en un Borde

def revisionEntradaySalida(laberinto,i,j):

    if j >= 0 and j < len(laberinto[i]) and  i >=0 and i < len(laberinto):
        if(revisarIzq(laberinto[i],j) and revisarDer(laberinto[i],j) and revisarArriba(laberinto,i,j) and revisarAbajo(laberinto,i,j)):
              return False
        else:
              return True
    else :
        return False

#Funcion    : revisionCaracteres
#
#Entradas   : Una matriz N x M
#Salidas    : Lista de Listas
#Descripcion: Permite devolver los caracteres fallidos con su posicion y problema

def revisionCaracteres(laberinto):

    permitidos = list("esox*")

    caracteres_fallidos = []

    i = 0
    
    while(i < len(laberinto)):

        j = 0
        
#Se revisa casilla por casilla
#Revisando si los caracteres corresponden a los permitidos
        
        while(j < len(laberinto[i])):

            if laberinto[i][j] not in permitidos:
                
                posicionyCaracter = []
                posicionyCaracter.append(i)
                posicionyCaracter.append(j)
                posicionyCaracter.append(laberinto[i][j])
                posicionyCaracter.append("caracter invalido")
                caracteres_fallidos.append(posicionyCaracter)


            elif laberinto[i][j] == 's' :

                if not(revisionEntradaySalida(laberinto,i,j)):

                    posicionyCaracter = []
                    posicionyCaracter.append(i)
                    posicionyCaracter.append(j)
                    posicionyCaracter.append(laberinto[i][j])
                    posicionyCaracter.append("Salida no en un borde")
                    caracteres_fallidos.append(posicionyCaracter)


            elif laberinto[i][j] == 'e' :
                
                if not(revisionEntradaySalida(laberinto,i,j)):

                    posicionyCaracter = []
                    posicionyCaracter.append(i)
                    posicionyCaracter.append(j)
                    posicionyCaracter.append(laberinto[i][j])
                    posicionyCaracter.append("Entrada no en un borde")
                    caracteres_fallidos.append(posicionyCaracter)
                
            j = j+1

        i = i+1

    return  caracteres_fallidos

#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////


#Funcion    : conteoEntradasySalidas
#
#Entradas   : Una matriz Laberinto
#Salidas    : Una lista de listas
#Descripcion: Permite entregar la posicion de cada entrada y salida del laberinto

def conteoEntradasySalidas(laberinto):


    entrada = []

    salida  = []

    total = []

    i = 0

    while(i < len(laberinto)):

        j = 0

        while(j < len(laberinto[i])):

#Se revisa casilla por casilla
#Revisando si los caracteres corresponden a los de entrada o salida

            if laberinto[i][j] == 's' :
            
                    posicionyCaracter = []
                    posicionyCaracter.append(i)
                    posicionyCaracter.append(j)
                    posicionyCaracter.append(laberinto[i][j])
                    salida.append(posicionyCaracter)


            elif laberinto[i][j] == 'e' :

                    posicionyCaracter = []
                    posicionyCaracter.append(i)
                    posicionyCaracter.append(j)
                    posicionyCaracter.append(laberinto[i][j])
                    entrada.append(posicionyCaracter)
                
            j = j+1

        i = i+1     

    total.append(entrada)
    total.append(salida)

    return total

#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////


#Funcion    : encontrarCamino
#
#Entradas   : Una matriz Laberinto, una lista y un String
#Salidas    : Booleano
#Descripcion: Permite encontrar los errores en el laberinto


def obtenerErrores(laberinto,entradasySalidas,nombreArchivo):

    errFilas        = errorFilas(laberinto)
    errCaracteres   = revisionCaracteres(laberinto)

    errEntradas     = []
    errSalidas      = []

    if len(entradasySalidas[0]) > 1 :

        errEntradas = entradasySalidas[0]

    if len(entradasySalidas[1])> 1 :

        errSalidas = entradasySalidas[1]

#Se busca crear una cadena gigante
#Esta cadena contiene todos los errores encontrados en el laberinto
        
    cadena = ""

    i = 0

    while(i < len(errFilas)):
        cadena = cadena + "Error en la fila : " + str(errFilas[i]) + "\n"
        i=i+1

    i = 0

    while(i < len(errCaracteres)):
        cadena = cadena + errCaracteres[i][3] + " : " + errCaracteres[i][2] + " ubicado en -> ("+str(errCaracteres[i][0])+","+str(errCaracteres[i][1])+") \n"
        i = i+1

    i = 0

    if len(errEntradas)>1:

        cadena = cadena + "Entradas Multiples \n"
            
        while(i < len(errEntradas)):

            cadena  = cadena + "Entrada en : (" + str(errEntradas[i][0]) + "," + str(errEntradas[i][1]) + ") \n" 
            i = i+1
                
    j = 0

    
    if len(errSalidas)>1 :
        
        cadena = cadena + "Salidas Multiples: \n"
            
        while(j < len(errSalidas)):

            cadena  = cadena + "Salida en : (" + str(errSalidas[j][0]) + "," + str(errSalidas[j][1]) + ") \n"
           
            j = j+1

#Luego esta cadena es escrita el el archivo de texto

    nombreArchivo = nombreArchivo + "errores.txt"

    if cadena == "" :
        return False
    elif(escribirArchivo(nombreArchivo,cadena)):
        return True

    
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////    


#Funcion    : encontrarCamino
#
#Entradas   : Una matriz Laberinto, cordenadas j e i una lista
#Salidas    : Booleano
#Descripcion: Funcion recursivaPermite encontrar el laberinto en el camino


def encontrarCamino(laberinto,i,j,camino):

    #Casos Base

    #Caso para cuando se encuentra la salida
    if(laberinto[i][j]=='s'):
        coordenada = []
        coordenada.append(i)
        coordenada.append(j)
        camino.append(coordenada)
        return True

    #Caso para cuando no se encuentra un lugar donde avanzar
    if(laberinto[i][j] == 'x' or laberinto[i][j] == '*' or (laberinto[i][j] != 'e' and laberinto[i][j] != 'o' and laberinto[i][j] != 's')):
        return False

    #Se registra la coordenada en el camino

    coordenada = []
    coordenada.append(i)
    coordenada.append(j)
    camino.append(coordenada)

    #Se marcan los puntos avanzados
    
    laberinto[i][j] =  '*'

    #Se realiza la recursion si no ocurre ninguno de los casos base
    
    if encontrarCamino(laberinto,i,j+1,camino):
        return True
    if encontrarCamino(laberinto,i-1,j,camino):
        return True
    if encontrarCamino(laberinto,i,j-1,camino):
        return True
    if encontrarCamino(laberinto,i+1,j,camino):
        return True

    #En caso de necesitar retroceder, se desmarca los puntos avanzados

    laberinto[i][j] =  'o'
    return False


#Funcion    : encontrarCamino
#
#Entradas   : 2 Strings
#Salidas    : Booleano
#Descripcion: Permite registrar el camino del laberinto en un archivo txt

def registrarCamino(nombreArchivo,camino):

    i = 0

    cadena = " Ruta encontrada: \n" 

#Se busca crear una cadena con la ruta entre la entrada y la salida
            
    while(i<len(camino)):

        cadena = cadena + "(" + str(camino[i][0])+","+str(camino[i][1])+")  \n"
        i = i +1

#Luego esta cadena es escrita en el archivo de texto

    nombreEscrito = nombreArchivo + "_Ruta.txt"
    
    if escribirArchivo(nombreEscrito,cadena):
        return True
    elif cadena == "":
        return False
   
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////

#Bloque Principal

#Entradas

nombreArchivo = input("Ingrese el nombre del archivo a leer(sin extension):")

#Procesamiento

#Primero se lee el archivo

nombrearchivoLeido = nombreArchivo + ".txt"
archivoLeido = leerArchivo(nombrearchivoLeido)

#Se crean 2 listas
#1 es una matriz que corresponde al laberinto
#la otra es una lista que almacena las entradas y las salidas

laberinto = crearLaberinto(archivoLeido)
entradaySalida = conteoEntradasySalidas(laberinto)


#Se crea una lista vacia camino
#luego se llama la funcion encontrarCamino para rellenar los elementos del camino

camino = []

if(len(entradaySalida[0])== 1 and len(entradaySalida[1]) ==1):
    recorre = encontrarCamino(laberinto,entradaySalida[0][0][0],entradaySalida[0][0][1],camino)
else:
    recorre = False


#Salidas

#Se escriben los archivos de salida

    
#Para escribir el archivo de error
if obtenerErrores(laberinto,entradaySalida,nombreArchivo) :
    print("Archivo escrito con errores del laberinto!")
else:
    print("No se encontraron errores, puede ser que exista camino sin conectar")

#Para escribir el archivo de ruta
if recorre:
    registrarCamino(nombreArchivo,camino)
    print("Ruta encontrada!")
else:
    print("No se pudo Registrar un camino")
    
    

