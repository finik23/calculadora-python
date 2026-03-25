# LIBRERÍAS

# import math  import sys  import datetime   import thinker
 
# from math import *   (Si lo quiero importar todo)

# math: Funciones matemáticas como sqrt(), sin(), cos(), pi

import math
print(math.sqrt(49))  # resultado = 7.0

# datetime: Manejo de fechas y horas

import datetime
now = datetime.datetime.now()
print(now)  # Output: Nos pone la fecha actual y hora

# random: Generación de números aleatorios


import random
print(random.randint(1, 10))  # Output: Random integer between 1 and 10

# def saludo(nombre): print("Hola", "!" + "nombre")   hacer nuestro módulo
# from moduloFina import saludo
# yo ="Fina"
# saludo(yo)

#def saludo(nombre):
#print("Hola", "!" + "nombre")

#from moduloFina import saludo

#yo = "Fina"

#saludo(yo)



# Crea un generador de contraseñas seguras usando los modulos:

# - random
# -string


import random
import string

contraseña = ""

for i in range(10):
    caracter = string.ascii_letters + string.digits + string.punctuation
    contraseña += random.choice(caracter)
    
    
print(contraseña)    



    


