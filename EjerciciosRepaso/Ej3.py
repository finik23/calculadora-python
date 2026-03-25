# Ejercicio 3: Lista de números pares
# Crea una clase Numeros con un atributo que sea una lista de enteros. ([] lista vacía)
# Incluye un método que devuelva solo los números pares de esa lista.


class Numeros:
    def __init__(self):
        self.numeros = []
        
    def agregar_numero(self, numero):
        self.numeros.append(numero)
        
    def obtener_pares(self):
        for numero in self.numeros:
            if numero % 2 == 0:
                print(numero)
                
                
num = Numeros()
num_agregar = int(input("Introduce un número (0 para terminar): "))
           
        
        