# Bitácora digital de mantenimiento del Diamond DA20-C1
# Proyecto de Lógica de Programación con datos simulados.

# Las listas se crean una sola vez, antes del menú.
cambios_aceite = []
revisiones_neumaticos = []
opcion = ""

while opcion != "0":
    print("\nBITÁCORA DIGITAL DEL DA20-C1")
    print("1. Registrar cambio de aceite y filtro")
    print("2. Registrar revisión de neumático")
    print("3. Consultar bitácora y pendientes")
    print("0. Salir")

    opcion = input("Ingrese una opción: ")

    # Opción 1. Guardar la fecha y las horas del cambio de aceite.
    if opcion == "1":
        print("\nRegistro de cambio de aceite y filtro")
        fecha_aceite = input("Ingrese la fecha del cambio (DD/MM/AAAA): ")
        horas_texto = input("Ingrese las horas acumuladas (número entero): ")

        # Validamos la entrada antes de convertirla a entero.
        if not horas_texto.isdecimal():
            print("Ingrese las horas como un número entero mayor o igual a cero.")
            continue

        horas_aceite = int(horas_texto)
        registro = {"fecha": fecha_aceite, "horas": horas_aceite}
        cambios_aceite.append(registro)

        print("Fecha ingresada:", fecha_aceite)
        print("Horas al momento del cambio:", horas_aceite)
        print("Total de cambios registrados:", len(cambios_aceite))

    # Opción 2. Guardar la rueda, la observación y su estado.
    elif opcion == "2":
        print("\nRegistro de revisión de neumático")
        print("1. Principal izquierda")
        print("2. Principal derecha")
        print("3. Nariz")

        rueda = input("Elige una rueda: ")

        if rueda == "1":
            posicion = "Principal izquierda"
        elif rueda == "2":
            posicion = "Principal derecha"
        elif rueda == "3":
            posicion = "Nariz"
        else:
            print("Posición de rueda inválida.")
            continue

        observacion = input("Ingrese la observación: ")
        seguimiento = input("¿Requiere seguimiento? 1. Sí / 2. No: ")

        if seguimiento != "1" and seguimiento != "2":
            print("Opción de seguimiento inválida.")
            continue

        revision = {
            "posicion": posicion,
            "observacion": observacion,
            "pendiente": seguimiento == "1"
        }
        revisiones_neumaticos.append(revision)
        print("Revisión de neumático registrada.")

    # Opción 3. Consultar los dos historiales de forma independiente.
    elif opcion == "3":
        print("\nConsulta de bitácora y pendientes")

        print("\nCambios de aceite y filtro")
        if not cambios_aceite:
            print("Aún no hay cambios de aceite y filtro registrados.")
        else:
            for cambio in cambios_aceite:
                print("Fecha:", cambio["fecha"], "| Horas:", cambio["horas"])

        print("\nRevisiones de neumáticos")
        if len(revisiones_neumaticos) == 0:
            print("Todavía no hay revisiones de neumáticos.")
        else:
            for revision in revisiones_neumaticos:
                print("Rueda:", revision["posicion"])
                print("Observación:", revision["observacion"])

                if revision["pendiente"]:
                    print("Estado: Pendiente")
                else:
                    print("Estado: Atendida")

    elif opcion == "0":
        print("Saliendo de la bitácora.")

    else:
        print("Opción inválida.")