def ejercicio1():
    n1 = int (input ("Escriba aqui su primer numero"))
    n2 = int (input ("Escriba aqui su segundo numero"))
    r = n1 + n2

    print("su primer numero es: ", n1)
    print("su segundo numero es: ", n2)
    print("La suma de los numeros es: ", r)

#ejercicio1()

def ejercicio2():
    arr = [] 
    for i in range(4): 
        numero = int(input("Escriba aquí el número: "))
        arr.append(numero)
        total = sum(arr)

    print("La suma total es:", total)
#ejercicio2()

def ejercicio3():
    n1 = int (input ("Escriba aqui su primer numero"))
    n2 = int (input ("Escriba aqui su segundo numero"))

    r = n1 * n2

    print("su primer numero es: ", n1)
    print("su segundo numero es: ", n2)
    print("La suma de los numeros es: ", r)
#ejercicio3()
    
def ejercicio4():
    n1 = float(int("Ingrese su numero con decimal"))

    r = n1 * n1

    print("su primer numero es: ", n1)
    print("El lado de la superficie representa: ", r)
#ejercicio4()

def ejercicio5():
    horas = int (input ("Escriba las horas"))
    minutos = int (input ("Escriba los minutos"))
    segundos = int (input ("Escriba los segundos"))

    r1 = (horas * 60) * 60
    r2 = minutos * 60
    r3 = r1 + r2 + segundos

    print("La cantidad de horas que subio es: " , horas , "y la cantidad de segundos es: " , r1)
    print("La cantidad de minutos que subio es: " , minutos , "y la cantidad de segundos es: " , r2)
    print("La cantidad de segundos que subio es: " , segundos)
    print("La cantidad total de segundos es: ", r3)
#ejercicio5()

def ejercicio6():
    base = float(input("Ingrese la base del triángulo: "))
    altura = float(input("Ingrese la altura del triángulo: ")) 

    superficie = (base * altura) / 2

    print("La superficie del triángulo es: ", superficie)
#ejercicio6()

def ejercicio7():
    arr = [] 
    for i in range(6): 
        numero = int(input("Escriba aquí el número: "))
        arr.append(numero) 
        total = sum(arr)

    divisor = 6
    promedio = total / divisor
    
    print("El promedio de los numeros es: ", promedio)
#ejercicio7()

def ejemplo():
    arr = [] 
    for i in range(6): 
        numero = int(input("Escriba aquí el número: "))

        arr.append(numero) 

    total = sum(arr)
    print("La suma total es:", total)

#ejemplo()

def ejercicio8():
    NumeroParcial = int (input("Ingrese su primer valor:"))
    NumeroTotal = int (input("Ingrese su segundo valor:"))
    
    porcentaje = (NumeroTotal * NumeroParcial) / 100

    print("El resultado en porcentaje es de: ", porcentaje ,"%")
#ejercicio8()

def ejercicio9()
    dia1 = float(input("Ingrese su primer valor de dia"))
ejercicio9()    