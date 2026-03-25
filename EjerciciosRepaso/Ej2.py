# Ejercicio 2: Contador de palabras
# Escribe una función que reciba una cadena de texto y devuelva cuántas palabras contiene.
# Luego, crea una clase Texto que use esa función como método y almacene el texto como atributo.


class Texto:
    def __init__(self, palabras):
        self.palabras = palabras
        
    def contar_palabras(self):
        self.palabras 
        return len(self.palabras.split())
    
    # Ejemplo de uso:
texto = input("Introduce una cadena de texto: ")
mi_texto = Texto(texto)
print("Número de palabras: ", mi_texto.contar_palabras())
            