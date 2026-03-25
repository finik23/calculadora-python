import json

contactos = {}

def añadir_contacto():
    nombre = input("Nombre: ").lower()
    telefono = input("Teléfono: ")
    contactos[nombre] = telefono


def buscar_contacto():
    nombre = input("Contacto a buscar: ").lower()

    if nombre in contactos:
        print("Nombre:", nombre)
        print("Teléfono:", contactos[nombre])
    else:
        print("El contacto introducido no existe")


def eliminar_contacto():
    nombre = input("Contacto a eliminar: ").lower()

    if nombre in contactos:
        del contactos[nombre]
        print("Contacto eliminado")
    else:
        print("Ese contacto no existe")


def mostrar_contactos():
    if contactos:
        for nombre, telefono in contactos.items():
            print(nombre, ":", telefono)
    else:
        print("No hay contactos guardados")


def guardar_contactos():
    with open("agenda.json", "w") as archivo:
        json.dump(contactos, archivo, indent=4)
    print("Contactos guardados en agenda.json")
    
def cargar_contactos():
        global contactos
        with open("agenda.json", "r") as archivo:
         contactos = json.load(archivo)
        print("Contactos cargados correctamente desde agenda.json")   


while True:
    print("\n1. Añadir contacto")
    print("2. Buscar contacto")
    print("3. Eliminar contacto")
    print("4. Mostrar contactos")
    print("5. Guardar contactos")
    print("6. Cargar contactos")
    print("7. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        añadir_contacto()

    elif opcion == "2":
        buscar_contacto()

    elif opcion == "3":
        eliminar_contacto()

    elif opcion == "4":
        mostrar_contactos()

    elif opcion == "5":
        guardar_contactos()
        
    elif opcion == "6":
        cargar_contactos()    

    elif opcion == "7":
        print("Saliendo del programa")
        break

    else:
        print("Opción no válida")
        
        
        
        
        
"""
 def cargar_contactos():
        global contactos
    try:
        with open("agenda.json", "r") as archivo:
            contactos = json.load(archivo)
        print("Contactos cargados correctamente desde agenda.json")
    except FileNotFoundError:
        print("No existe el archivo agenda.json, la agenda está vacía")
"""       