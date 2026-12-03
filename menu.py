def mostrarMenu():
    print("=== Menu Principal ===")
    print("1. ingresar atleta")
    print("2. Buscar atleta")
    print("3. Eliminar atleta")
    print("4. Actualizar estado")
    print("5. Mostrar atletas")
    print("6. Salir")


def leerOpcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Error: Debe ingresar un número entre 1 y 6.")
        except (ValueError, TabError):
            print("Error: Debe ingresar un número entero válido.")
    return opcion


def validarNombre(nombre):
    return len(nombre.strip()) > 0


def validarEdad(edad):
    return edad > 0


def validarRendimiento(rendimiento):
    return 0.0 <= rendimiento <= 10.0


def agregarAtleta(listaAtletas):
    nombre = input("Ingrese nombre completo del atleta: ")
    if not validarNombre(nombre):
        print("Error: Caracter invalido intente de nuevo...")
        return

    try:
        edad = int(input("Ingrese edad del atleta: "))

    except (ValueError, TabError):
        print("Error: Debe ser un número entero mayor que cero.")
        return

    if not validarEdad(edad):
        print("Error: Debe ser un número entero mayor que cero.")
        return

    try:
        rendimiento = float(input("Ingrese rendimiento del atleta (0.0-10.0): "))
    except (ValueError, TabError):
        print("Error: El rendimiento debe ser un número decimal entre 0.0 y 10.0.")
        return

    if not validarRendimiento(rendimiento):
        print("Error: El rendimiento debe ser un número decimal entre 0.0 y 10.0.")
        return

    atleta = {
        "nombre": nombre.strip(),
        "edad": edad,
        "rendimiento": rendimiento,
        "activo": False
    }
    listaAtletas.append(atleta)
    print("Atleta agregado exitosamente.")


def buscar_atleta(listaAtletas, nombreBuscar):
    for i in range(len(listaAtletas)):
        if listaAtletas[i]["nombre"] == nombreBuscar:
            return i
    return -1


def actualizar_estado(listaAtletas):
    for atleta in listaAtletas:
        if atleta["rendimiento"] >= 7.5:
            atleta["activo"] = True
        else:
            atleta["activo"] = False


def mostrar_atletas(listaAtletas):
    actualizar_estado(listaAtletas)
    print("== Lista Atletas ==")
    if len(listaAtletas) == 0:
        print("No hay atletas registrados.")
        return

    for atleta in listaAtletas:
        estado_texto = "Activo" if atleta["activo"] else "Inactivo"
        print(f"Nombre: {atleta['nombre']}")
        print(f"Edad: {atleta['edad']}")
        print(f"Rendimiento: {atleta['rendimiento']}")
        print(f"Estado: {estado_texto}")