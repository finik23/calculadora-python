import random

colores = ["rojo", "azul", "verde"]   --> random.choice para listas o tuplas
print(random.choice(colores))

print(random.choice("hola"))  # De la palabra hola cada vez va saliento aleatoriamente una letra:a, l, o...


import random

print(random.randint(1, 6))  # da aleatoriamente un número del 1 al 6: 5, 4, 3...