

#Funciones de lectura de Archivos


def leerArchivo(nombreArchivo):
    archivo = open(nombreArchivo,'r')
    lista = []
    for linea in archivo:
        lista.append(linea)
    archivo.close()
    return lista

#Funciones que permiten crear listas

#Lista de Nombres

def listaNames(listaArchivo):
    largo = len(listaArchivo)
    i = 0
    listaNombres= []
    
    while(i < largo):
        listaAux = []
        listaAux = listaArchivo[i].split(',')
        listaNombres.append(listaAux[0])
        i = i+1

    return listaNombres

#Lista de Notas


def listaNotas(listaArchivo):
    i = 0
    listaNotas = []

    while(i < len(listaArchivo)):
        j = 1
        listaAux    = []
        listaApoyo  = []
        listaAux    = listaArchivo[i].strip()
        listaAux    = listaArchivo[i].split(',')
        while(j < len(listaAux)):
            listaApoyo.append(float(listaAux[j]))
            j  =  j+1
        listaNotas.append(listaApoyo)    
        i = i+1

    return listaNotas

#Lista de Regalos

def listaRegalos(listaArchivo):

    i = 0
    listaGift =  []

    while(i < len(listaArchivo)):
        j = 1
        listaAux    = []
        listaApoyo  = []
        listaAux    = listaArchivo[i].strip()
        listaAux    = listaArchivo[i].split(',')
        while(j < len(listaAux)):
            listaApoyo.append(listaAux[j])
            j=j+1
        listaGift.append(listaApoyo)
        i = i+1

    return listaGift


#Funcion que permite calcular los regalos de los ninhos

def regalosPorCabeza(promedio):
    
    if(promedio <=7.0 and promedio >= 6.5):
        return 5
    elif(promedio <=6.4 and promedio >= 6.0):
        return 4
    elif(promedio <=5.9 and promedio >= 5.5):
        return 3
    elif(promedio <=5.4 and promedio >= 5.0):
        return 2
    elif(promedio <=4.9 and promedio >= 4.0):
        return 1
    else :
        return 0
        
        
#Funcion que permite los regalos en base al promedio de sus notas

def promedioyRegalos(notasAlumno):

    i=0
    promedio = 0
    while(i<len(notasAlumno)):
        promedio = promedio + notasAlumno[i]
        i = i+1
    promedio = promedio/len(notasAlumno)
    return regalosPorCabeza(promedio)

#Funcion que permite los regalos de los ninhos

def regalosDisp(listaNotas):

    i = 0
    listaPromedios = []

    while(i<len(listaNotas)):
          listaPromedios.append(promedioyRegalos(listaNotas[i]))
          i = i+1

    return listaPromedios

#Funcion que permite asignar regalos a los ninhos:

def asignacion(listaPromedios,listaNombres,listaRegalos):

    i = 0
    asignar = []

    while(i<len(listaPromedios)):
        aux = ""
        j = 0
        aux = aux + listaNombres[i] + "  Recibe : "
        if(listaPromedios[i] == 0):
            aux = aux + " carbon!! \n"
        else:
            while(j<len(listaRegalos[i]) and j< listaPromedios[i]):
                aux = aux + "   " + listaRegalos[i][j]
                j = j+1
            aux = aux +  " \n"   
        asignar.append(aux)
        i = i+1
    return asignar  
            
#Funcion que permite escribir archivos:

def escribirArchivo(nombreArchivo,listaArchivo):

    archivo = open(nombreArchivo,'w')

    i = 0
    while(i<len(listaArchivo)):
        archivo.write(listaArchivo[i])
        i = i + 1

    archivo.close()    

    return True    

    




            
    
