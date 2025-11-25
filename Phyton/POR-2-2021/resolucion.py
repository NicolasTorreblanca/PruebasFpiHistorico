# FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA
# SECCIÓN DEL CURSO: 0-G-3
# PROFESOR DE TEORÍA: AILEEN ESPARZA
# PROFESOR DE LABORATORIO: JULIO FUENTEALBA
#
# AUTOR
# NOMBRE: Bastian Alejandro Arias Cerda
# RUT: 20.590.349-6
# CARRERA: Ingeniería Civil en Industrias
# DESCRIPCIÓN DEL PROGRAMA ...Este programa cumple la funcion de leer archivos, evaluarlos y entregar un texto con el nombre y los regalos correspondientes.

#importamos las funciones dadas por el enunciado desde el archivo Jojojo.py
#from Jojojo import leer_archivo , escribir_archivo
#Creo una funcion que servira para calcular el promedio de los niños
def suma_bondad(ListaX):

    largo = length(listaX)
    
    
    suma=float (ListaX[1])+float (ListaX[2])+float (ListaX[3])+float (ListaX[4])+float (ListaX[5])+float (ListaX[6])+float (ListaX[7])+float (ListaX[8])+float (ListaX[9])+float (ListaX[10])+float (ListaX[11])+float (ListaX[12])
    promedio=suma/12

    return promedio
#Asignamos una variable al archivo de bondad
#notasX=leer_archivo('bondad.txt')

#Asignamos una variable al archivo de los pedidos
#pedidosX=leer_archivo('pedidos.txt')
k=0

pedidosF=pedidosX[k]

pedidosB=pedidosF.split(',')
#print(pedidosB)
#Con el iterador i evaluaremos a cada niño 
i=0
#En esta lista se iran añadiendo los regalos de los niños
Lista_Final=[]
#En esta variable se determina la cantidad de niños
Contador_niños=len(notasX)

#BLOQUE PRINCIPAL

#En este procesamiento se obtienen el promedio y la cantidad de regalos que obtiene cada niño
while i< Contador_niños:
    niñoX=notasX[i]
    listaX=niñoX.split(',')
    promedio=suma_bondad(listaX)


    
    print(promedio)
    if promedio >=1 and promedio <=3.9:
        regalos=0
      
        print('cantidad de regalos',listaX[0] ,'Carbón')       
        
    elif promedio>=4 and promedio <=4.9:
        regalos=1
       
        print('cantidad de regalos',listaX[0],regalos)
        
    elif promedio>=5 and promedio <=5.4:
        
        regalos=2
       
        print('cantidad de regalos',listaX[0],regalos)
        
    elif promedio>=5.5 and promedio <=5.9:
        regalos=3
        
        print('cantidad de regalos',listaX[0],regalos)
    elif promedio>=6 and promedio <=6.4:
        regalos=4
        
        print('cantidad de regalos',listaX[0],regalos)
        
    elif promedio>=6.5 and promedio <=7:
        regalos=5
        
        print('cantidad de regalos',listaX[0],regalos)

   
    
    i=i+1
#Salida
escribir_archivo('regalos.txt',listaX[0]) 



