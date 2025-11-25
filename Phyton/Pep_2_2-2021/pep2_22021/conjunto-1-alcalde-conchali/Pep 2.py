# FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCION DEL CURSO: 1-C-1
# PROFESOR DE TEORIA: FELIPE FUENTES
# PROFESOR DE LABORATORIO: JAVIER SALAZAR
#
# AUTOR
# NOMBRE: BENJAMIN IBACETA MARDONES
# RUT: 21.273.330-K
# CARRERA: INGENIERIA EJECUCION INDUSTRIAL
# DESCRIPCION DEL PROGRAMA
#
# SERVEL NOS PIDIÓ COMO INGENIERIO REALIZAR UN PROGRAMA QUE A PESAR DE SER UNA ORGANIZACIÓN BASTANTE RAPIDA PARA PODER CONTAR LOS VOTOS
# NO SE SALVA DE LA GESTIÓN QUE HAY DETRÁS, PIDIENDONOS EN SI QUE APOYE A LA RESOLUCION
# DE LOS PROBLEMAS QUE EXITEN ACTUALMENTE  EN LA REVISÓN Y CÁLCULO DE LOS RESULTADOS DE LOS PROCESOS ELECTORALES
#
# PARA ELLO, SE PROPONE ESCRIBIR UN PROGRAMA EN PHYTON QUE PUEDA LEER 
# LOS RESULTADOS DE CADA MESA Y AGRUPARLOS SEGUN LA COMUNA
# DE ESA MESA
###########################################


#Bloque de Funciones

# Primero haremos que el codigo pueda leer nuestra información recolectada


#Entrada: Nombre del archivo
#Salida: Lista con contenido del archivo
#Funcion: Se permite ingresar el contenido del archivo en una lista


# Sugerencia: Usamos encoding= utf-8, para solucionar posible error con la funcion open()

def leer_archivos(nombrearchivos):
    archivo= open(nombrearchivos,'r',encoding='utf-8')
    lista=[]
    for linea in archivo:
         lista.append(linea)
    archivo.close()
    return lista


#####################################

#Bloque Principal

#Entradas

numero_mesas = input("Ingresar mesas Servel : ")


#Procesamiento

numero_mesas = int(numero_mesas)

i = 0

while(i < numero_mesas):

    # Se lee el archivo de texto para cada mesa    
    mesa_leida = i+1
    mesa_leida = str(mesa_leida)

    nombrearchivos = "mesa-" + mesa_leida+ ".txt"

    lista = leer_archivos(nombrearchivos)

    #Salidas
    # Se entrega en pantalla el contenido de cada archivo    
    print(lista)

    i  = i+1

#Fin del programa

          

    
   
         
