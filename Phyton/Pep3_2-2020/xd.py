
def contar(lista,elemento):
    i = 0
    apariciones = 0
    while(i<len(lista)):
        if lista[i] == elemento:
            apariciones = apariciones + 1
        i = i+1
    return apariciones 


def mayor(lista):

    mayor = lista[0]
    for i in lista:
        if i > mayor:
            mayor = i
    return mayor
    
def modaFilas(lista):

    repeticiones = 0
    
    for i in lista:                                                                              
        apariciones = contar(lista,i)
        if apariciones > repeticiones:                                                       
            repeticiones = apariciones                                                       
                                                                                         
    modas = []                                                                               
    for i in lista:                                                                              
        apariciones = contar(lista,i)                                                        
        if apariciones == repeticiones and i not in modas:                                   
            modas.append(i)
    return mayor(modas)
