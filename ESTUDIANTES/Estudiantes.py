#estudiantes = {
  #  "fina": {
   #     "apellido1": "sanchez",
    #    "apellido2": "martinez",
     #   "direccion": "calle de la libertad 3",
      #  "telefono": "666333222",
       # "asignatura": "python"
   # }
#}

estudiantes = {}

while True:
    
    print("\n1. Añadir estudiante: ")
    print("2. Buscar estudiante: ")
    print("3. Eliminar estudiante: ")
    print("4. Mostrar estudiantes: ")
    print("5. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        nombre = input("Nombre: ").strip().lower()
        apellido1 = input("Primer apellido: ")
        apellido2 = input("Segundo apellido: ")
        direccion = input("Dirección: ")
        telefono = input("Número de Teléfono: ")
        asignatura = input("Asignatura: ")
        
        estudiantes[nombre] = {
            "apellido1": apellido1,
            "apellido2": apellido2,
            "direccion": direccion,
            "telefono": telefono,
            "asignatura": asignatura
        }
        
    elif opcion == "2":
        
        nombre = input("Nombre del estudiante").strip().lower()    
        
        if nombre in estudiantes:
            
            alumno = estudiantes[nombre]
            
            print("Nombre:", nombre)
            print("Apellido 1:", alumno["apellido1"])
            print("Apellido 2:", alumno["apellido2"])
            print("Dirección:", alumno["direccion"])
            print("Teléfono:", alumno["telefono"])
            print("Asignatura:", alumno["asignatura"])
            
        else:
            print("Este estudiante no existe")  
              
            
    elif opcion == "3":
        
        nombre = input("Introduce el estudiante a eliminar: ").strip().lower()
        
        if nombre in estudiantes:
            del estudiantes[nombre]
            print("Estudiante eliminado")
            
        else:
            print("Estudiante inexistente")    
            
    elif opcion == "4":
        
        if not estudiantes:
            print("No hay estudiantes registrados")        
            
        else:
            for nombre, datos in estudiantes.items():
                
                print("\nNombre:", nombre)
                print("Apellido 1:", datos["apellido1"])
                print("Apellido 2:", datos["apellido2"])
                print("Dirección:", datos["direccion"])
                print("Teléfono:", datos["telefono"])
                print("Asignatura:", datos["asignatura"])
                
                
    elif opcion == "5":
        print("Saliendo del programa")            
        break
    
    else:
        print("Opción no válida")
        
                