import random
#ROLLDICE
#Función en phyton que emula la un dado de x caras
#Su entrada es X, que representa el numero de caras del dado
#Su salida un numero entero, que representa la cara que arroja el dado
def dado(x):
    x = x+1
    numero = random.randrange(1,x,1)
    return numero

print("Dado de X caras")
contador = 0
while(contador == 0):
    caras = input("Cuantas caras desea para el dado?:") 
    cara=int(caras)
    if cara > 0 :
        eleccion = "a"
        while(eleccion != "no"):
                eleccion = input("¿Desea tirar el Dado?:")
                if eleccion == "si":
                    numero = dado(cara)
                    print("El dado indica:",numero)
                elif eleccion == "no":
                    print("Cambiando las caras")
                else :
                    print("Ingrese un termino valido")
    else:
        print("Ingrese un numero de caras valido")
    continuar = input("¿Desea continuar?:")
    if continuar == "no":
        print("Cerrando programa")
        contador = 1
        
