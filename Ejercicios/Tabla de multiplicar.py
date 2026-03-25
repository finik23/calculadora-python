 # Escribe un programa que permita generar la tabla de multiplicar de un número entero
 # positivo N, comenzando desde 1.
 # Si el usuario escribe un número incorrecto, el programa no se ejecuta.
 # En cambio, pregunta de nuevo la información hasta que el dato ingresado
 # sea correcto.



n = int(input("Introduzca un número entero positivo: "))
 
if n > 0:
            
                
    for i in range(1,11):   # Me realiza la tabla del número que ponga del 1 al 10
        print(n, "por", i, "es igual a:", n*i)
     
else:
    print("El número introducido no es correcto. Prueba de nuevo")    