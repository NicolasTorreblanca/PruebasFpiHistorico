def factorial(numero):
    if numero == 0:
        return 1
    else:
        return numero*factorial(numero-1)

def fact(n):
    return tail_fact(n,1)

def tail_fact(n,a):
    if n == 0:
        return a
    else:
        return tail_fact(n-1,n*a)

def desviacionestandar(prom,n,promedio):
    i=0 
    rep = 0.0
    while(i<n-1):      
        rep = rep + (((float(prom[i]) -promedio)**2)/n-1) 
        i = i +1
    return rep    
        

x= 0
n= 0
y= 0.0
suma = 0.0
lista =[]
while ( y != 0.1):
    x = input(" m : ")
    lista.append(x) 
    y = float(x)
    suma = suma + y
    n = n+1 

cantidad = n


promedio = (suma /cantidad)

print(desviacionestandar(lista,n,promedio))
