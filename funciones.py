from menu import (
    mostrarMenu,
    leerOpcion,
    agregarAtleta,
    buscarAtleta,
    actualizarEstado,
    mostrarAtletas
)

atletas = []
opcion = 0

while opcion != 6:
    mostrarMenu()
    opcion = leerOpcion()

    if opcion == 1:
        agregarAtleta(atletas)

    elif opcion == 2:
        nombre = input("Ingrese el nombre del atleta a buscar: ")
        posicion = buscarAtleta(atletas, nombre)
        if posicion != -1:
            atleta = atletas[posicion]
            estado_texto = "Activo" if atleta["activo"] else "Inactivo"
            print(f"Atleta encontrado en la posición {posicion}:")
            print(f"Nombre: {atleta['nombre']} | Edad: {atleta['edad']} | Rendimiento: {atleta['rendimiento']} | Estado: {estado_texto}")
        else:
            print(f"El atleta '{nombre}' no se encuentra registrado.")

    elif opcion == 3:
        nombre = input("Ingrese el nombre del atleta a eliminar: ")
        posicion = buscarAtleta(atletas, nombre)
        if posicion != -1:
            atletas.pop(posicion)
            print(f"El atleta '{nombre}' ha sido eliminado")
        else:
            print(f"El atleta '{nombre}' no se encuentra registrado correctamente")

    elif opcion == 4:
        actualizarEstado(atletas)
        print("Estados actualizados")

    elif opcion == 5:
        mostrarAtletas(atletas)

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva Pronto...")