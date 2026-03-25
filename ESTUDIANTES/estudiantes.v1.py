estudiantes = {}

while True:

    print("\n1. Añadir estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar estudiantes")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":

        nombre = input("Nombre: ").strip().lower()
        apellido1 = input("Primer apellido: ").strip()
        apellido2 = input("Segundo apellido: ").strip()
        
        # Diccionario anidado para la dirección
        tipo_via = input("Tipo de vía (Calle, Avenida, Plaza…): ").strip()
        numero = input("Número: ").strip()
        tipo_vivienda = input("Tipo de vivienda (Piso, Casa, Apartamento…): ").strip()

        direccion = {
            "tipo_via": tipo_via,
            "numero": numero,
            "tipo_vivienda": tipo_vivienda
        }

        telefono = input("Teléfono: ").strip()
        asignatura = input("Asignatura: ").strip()

        estudiantes[nombre] = {
            "apellido1": apellido1,
            "apellido2": apellido2,
            "direccion": direccion,
            "telefono": telefono,
            "asignatura": asignatura
        }

        print("Estudiante añadido")

    elif opcion == "2":

        nombre = input("Nombre del estudiante: ").strip().lower()

        if nombre in estudiantes:

            alumno = estudiantes[nombre]

            print("\nNombre:", nombre)
            print("Apellido 1:", alumno["apellido1"])
            print("Apellido 2:", alumno["apellido2"])
            print("Dirección:")
            print("  Tipo de vía:", alumno["direccion"]["tipo_via"])
            print("  Número:", alumno["direccion"]["numero"])
            print("  Tipo de vivienda:", alumno["direccion"]["tipo_vivienda"])
            print("Teléfono:", alumno["telefono"])
            print("Asignatura:", alumno["asignatura"])

        else:
            print("Estudiante no encontrado")

    elif opcion == "3":

        nombre = input("Nombre del estudiante a eliminar: ").strip().lower()

        if nombre in estudiantes:
            del estudiantes[nombre]
            print("Estudiante eliminado")
        else:
            print("No existe ese estudiante")

    elif opcion == "4":

        if not estudiantes:
            print("No hay estudiantes registrados")

        else:
            for nombre, datos in estudiantes.items():

                print("\nNombre:", nombre)
                print("Apellido 1:", datos["apellido1"])
                print("Apellido 2:", datos["apellido2"])
                print("Dirección:")
                print("  Tipo de vía:", datos["direccion"]["tipo_via"])
                print("  Número:", datos["direccion"]["numero"])
                print("  Tipo de vivienda:", datos["direccion"]["tipo_vivienda"])
                print("Teléfono:", datos["telefono"])
                print("Asignatura:", datos["asignatura"])

    elif opcion == "5":
        print("Saliendo del programa")
        break

    else:
        print("Opción no válida")