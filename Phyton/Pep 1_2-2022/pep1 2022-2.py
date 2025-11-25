#Bloque de Funciones

# Funcion tiempoFormato_a_tiempoSegundos
# Entrada: String
# Salida: Flotante
# Funcionamiento: Permite transformar un string del formato de tiempo a un flotante 

def tiempoFormato_a_tiempoSegundos(tiempoFormato):
    tiempoSegundos = 0
    tiemposString =[]
    auxiliar = ""

    #Se Manipula el tiempo para pasarlo a formato String

    tiemposAuxiliar = tiempoFormato.split(':')
    auxiliar = tiemposAuxiliar[1].split(',')
    tiemposAuxiliar[1] = auxiliar

    #Se Manipula el tiempo para pasarlo a formato lista
    #Se hace para identificar mas facil minutos/segundos/milisegundos

    tiemposString.append(tiemposAuxiliar[0])
    tiemposString.append(tiemposAuxiliar[1][0])
    tiemposString.append(tiemposAuxiliar[1][1])

    # Pasamos los elementos de la lista tiempoString a Segundos

    minutos = 60 * float(tiemposString[0])
    segundos = float(tiemposString[1])
    milisegundos = float(tiemposString[2])/1000
    tiempoSegundos = minutos + segundos + milisegundos

    return tiempoSegundos


# Funcion determinarPosiciones
# Entrada: listaFlotantes
# Salida: lista Flotantes
# Funcionamiento: Ordena los tiempos desde el mejor hasta el peor


def determinarPosiciones(tiemposCorredores):

    posiciones = []
    corredores = len(tiemposCorredores)

    
    while len(posiciones) < corredores:

        i = 0
        minimo = tiemposCorredores[i]
        while i < len(tiemposCorredores):
            if tiemposCorredores[i] <= minimo:
                minimo = tiemposCorredores[i]
                posicionminimo = i
            i = i+1
        posiciones.append(minimo)
        tiemposCorredores.pop(posicionminimo)

    return posiciones

# Funcion determinarMedallero
# Entrada: listaFlotantes x listaFlotantes
# Salida: listaEnteros
# Funcionamiento: determina Que medalla obtiene cada tiempo

def determinarMedallero(posiciones,tiemposMedallas):
    
    oro = 0
    plata = 0
    bronce = 0
    
    i = 0
    while i < len(posiciones):

        if posiciones[i] <= tiemposMedallas[0]:

            oro = oro + 1

        elif posiciones[i] <= tiemposMedallas[1] and posiciones[i] > tiemposMedallas[0]:
            
            plata = plata + 1
            
        elif posiciones[i] <= tiemposMedallas[2] and posiciones[i] > tiemposMedallas[1]:
            
            bronce = bronce +1
            
        i = i+1

    medallero = []
    medallero.append(oro)
    medallero.append(plata)
    medallero.append(bronce)
    
    return medallero
    
# Funcion tiempoSegundos_a_tiempoFormato
# Entrada: flotante
# Salida: Segundos
# Funcionamiento: Permite pasar un tiempo de flotante al formato en String



def tiempoSegundos_a_tiempoFormato(tiempoSegundos):
    
    minutos = int(tiempoSegundos//60.0)
    segundos = int(tiempoSegundos - minutos*60)
    milisegundos = int(((tiempoSegundos - minutos*60)- segundos)*1000.0)    

    tiempoFormato = ""

    if segundos >= 0 and segundos <= 9:
        tiempoFormato = str(minutos) + ":0" +str(segundos) + ","+str(milisegundos)
    else:
        tiempoFormato = str(minutos) + ":" +str(segundos) + ","+str(milisegundos)
    return tiempoFormato

# Funcion procesarCorredores
# Entrada: listaString x listaString
# Salida: String
# Funcionamiento: Indica los mejores y peores tiempos, las medallas de cada tiempo, y el orden de los tiempos en ascendente


def procesarCorredores(tiemposCorredores,tiemposMedallas):

    i = 0
    tiemposSegundosCorredores = []
    tiempoSegundosMedallas = []
    
    while i < len(tiemposCorredores):
    
        tiemposSegundosCorredores.append(tiempoFormato_a_tiempoSegundos(tiemposCorredores[i]))
        i = i+1

    i = 0
    while i < len(tiemposMedallas):

        tiempoSegundosMedallas.append(tiempoFormato_a_tiempoSegundos(tiemposMedallas[i]))
        i = i+1
        
    posiciones = determinarPosiciones(tiemposSegundosCorredores)
    medallero = determinarMedallero(posiciones,tiempoSegundosMedallas)

    cadena = ""

    cadena = cadena + "Mejor tiempo: " + tiempoSegundos_a_tiempoFormato(posiciones[0]) + "\n"
    cadena = cadena + "Peor tiempo: " + tiempoSegundos_a_tiempoFormato(posiciones[len(posiciones)-1]) + "\n"

    cadena = cadena + "Oro: "+ str(medallero[0])+ "\n"
    cadena = cadena + "Plata: "+ str(medallero[1])+ "\n"
    cadena = cadena + "Bronce: "+ str(medallero[2])+ "\n"

    cadena = cadena + "Tiempos ordenados:"+ "\n"
    
    j = 0
    while j < len(posiciones):

        cadena = cadena + tiempoSegundos_a_tiempoFormato(posiciones[j]) + "\n"
        j = j+1

    return cadena


# Bloque principal

#Entradas

cantidadTiempos = int(input("n:"))

i=1
tiemposCorredores = []
tiemposMedallas = ["5:47,914","6:01,013","6:03,607"]

while(i <= cantidadTiempos):
    tiempoCorredor = input("tiempo"+str(i)+":")
    tiemposCorredores.append(tiempoCorredor)
    i =i+1

#Procesamiento
salida = procesarCorredores(tiemposCorredores,tiemposMedallas)

#Salidas

print(salida)


