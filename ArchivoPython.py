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
    n1 = float(input("Ingrese su numero con decimal"))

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
    
    porcentaje = (NumeroTotal / NumeroParcial) * 100

    print("El resultado en porcentaje es de: ", porcentaje ,"%")
#ejercicio8()

def ejercicio9():
    fecha = int (input("Introduce la fecha en forma DDMMAAAA"))
    primaveras = fecha % 10000
    mes = (fecha //10000) %100
    dia = fecha // 1000000
    print("El Año que introdujo fue: " , primaveras)
    print("El mes que introdujo fue: " , mes)
    print("El dia que introdujo fue: " , dia)
#ejercicio9()    

def ejercicio10():

    ExamenesParciales = float(input("Ingrese la nota de los examenes parciales"))
    TrabajosPracticos = float(input("Ingrese la nota e los trabajos practicos"))
    ExamenIntegrador = float(input("Ingrese la nota del examen integrador"))

    notaFinal = (ExamenesParciales * 0.30) + (TrabajosPracticos * 0.20) + (ExamenIntegrador * 0.50)
    
    if notaFinal > 10 or notaFinal < 0:
        print("La nota que ingreso es incorrecta")
    elif notaFinal >= 6:
        print("El estudiante aprobo")
        print("La nota final del estudiante es: ", notaFinal)
    else:
        print("El estudiante desaprobo")
        print("La nota final del estudiante es: ", notaFinal)

#ejercicio10()

def ejercicio11():
    salario_base = 5500
    comision_por_auto = 200
    porcentaje_adicional = 0.05

    autos_vendidos = int(input("¿Cuántos autos vendió?: "))
    valor_auto = float(input("¿Cuál es el precio del auto?: "))

    pago_comision = autos_vendidos * comision_por_auto
    
    pago_porcentaje = (autos_vendidos * valor_auto) * porcentaje_adicional
    
    salario_total = salario_base + pago_comision + pago_porcentaje

    print("\n--- Resultados ---")
    print("Sueldo fijo:", salario_base)
    print("Comisión por cantidad:", pago_comision)
    print("Comisión por valor de venta:", pago_porcentaje)
    print("---------------------------")
    print("SALARIO TOTAL A PAGAR:", salario_total)

# Ejecutamos la función
ejercicio11()
