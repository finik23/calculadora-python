class Persona:
    def __init__(self):
        self.__sexualidad = "heterosexual"
        
        
    def get_sexualidad(self):    # Método para obtener el valor del atributo privado __sexualidad  (get accesor)
        return self.__sexualidad
    
    def set_sexualidad(self, sexo):    # Método para modificar el valor del atributo privado __sexualidad (set modificador)
        self.__sexualidad = sexo

Pepe = Persona()
print(Pepe.get_sexualidad())  # 'heterosexual'
Pepe.set_sexualidad("homosexual")
print(Pepe.get_sexualidad())  # 'homosexual'