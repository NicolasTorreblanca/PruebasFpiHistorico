def leerArchivo(nombreArchivo):
    archivo = open(nombreArchivo,'r')
    lista = []
    for linea in archivo:
        lista.append(linea)
    archivo.close()
    return lista

def coordenadas(listaArchivo):
    largo = len(listaArchivo)
    i = 0
    listaCoordenadas= []
    
    while(i < largo):
        j = 0
        listaAux    = []
        listaApoyo  = []
        listaAux    = listaArchivo[i].strip()
        listaAux    = listaArchivo[i].split(' ')
        while(j < len(listaAux)):
            listaApoyo.append(int(listaAux[j]))
            j  =  j+1
        listaCoordenadas.append(listaApoyo)    
        i = i+1

    return listaCoordenadas

def solIterativa(listaPos):

    avanzado = listaPos[0] - listaPos[1]

    if avanzado <= 0 :
        return -1

    else:

        dias = 0
        distancia = listaPos[2]

        while(distancia > 0):

            if(distancia > avanzado):
                distancia = distancia - avanzado
                dias = dias + 4
            else:
                resto = 4 * (distancia/avanzado)
                distancia = -1      
    return int(dias + resto)


def solRecursiva(avanzado,distancia,dias):

    if avanzado <= 0 :
        return -1
    elif avanzado > distancia:
        return int(dias + 4*(distancia/avanzado))
    else:
        return solRecursiva(avanzado,distancia-avanzado,dias+4)
        

        
#def solProblema(listaCoordenadas,verificador):

    
