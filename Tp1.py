#practico 1 
import math

# ejercicio 1   {}
print ("Hola Mundo!")

# ejercicio 2
nombre=input( "¿como es tu nombre? ")
print( f"hola {nombre} !")

#ejercicio 3
name= input("¿como es tu nombre?")
apellido= input("¿como es tu apellido?")
edad= input("¿cuantos años tienes?")
lugar= input("¿cual es tu lugar de residencia?")
print(f"hola soy {name} {apellido},tengo {edad} y vivo en {lugar} ")

# ejercicio 4 
radio= int(input("ingresa el radio del circulo"))
area = math.pi * (radio ** 2)
perimetro = math.pi * (2* radio)
print(f"el area del circulo es : {area} y su perimetro {perimetro}")

#ejercicio 5 
segundos= int(input("ingrese los segundos, que desea ver en hora"))
hora= ( segundos // 3600)
minutos= (segundos % 3600) // 60
print(f"{hora} horas,{minutos} minutos")

#ejecercio 6
tabla= int(input("introduce el numero que desea ver su tabla!"))
print (f"La tabla del {tabla} es :")
print(tabla * 1 )
print(tabla * 2 )
print(tabla * 3 )
print(tabla * 4 )
print(tabla * 5 )
print(tabla * 6 )
print(tabla * 7 )
print(tabla * 8)
print(tabla * 9)
print(tabla * 10)

#ejercicio 7
print("introduce dos numeros distintos de 0")
cuenta1= int(input("introduce el primer numero!"))
cuenta2= int(input("introduce el segundo numero!"))
suma= (cuenta1 + cuenta2)
resta=(cuenta1 - cuenta2)
multiplicacion= (cuenta1 * cuenta2)
division=(cuenta1 / cuenta2)
print(f"suma :{suma} ")
print(f"resta :{resta} ")
print(f"multiplicacion :{multiplicacion} ")
print(f"division :{division} ")

#ejercicio 8
print("!!INDICE DE MASA CORPORAL!!")
peso=float(input("introduce tu peso!"))
altura=float(input("introduce tu altura"))
indice_de_masa_corporal= (peso / (altura **2))
print(f"tu indice de masa corporal es: {indice_de_masa_corporal}")

#ejercicio 9
print("introduce la temperatura actual, en grados CELSIUS!!")
celsius=float(input(":"))
fahrenheit= ((9/5) * celsius + 32)
print(f"{celsius}°C, equivalen a {fahrenheit}°F")

#ejercicio 10
print("!!!INTRODUCE 3 NUMEROS!!!")
numero1=float(input("introduce el primero"))
numero2=float(input("introduce el segundo"))
numero3=float(input("introduce el tercero"))
promedio= ((numero1 + numero2+ numero3) / 3)
print(f"el promedio de los numeros ingresados es :{promedio} ")

