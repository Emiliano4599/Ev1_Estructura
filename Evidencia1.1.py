import datetime

FORMATO_FECHA = "%d/%m/%Y"
FECHA_ACTUAL = datetime.date.today()
TURNOS = {"M": "Matutino", "V": "Vespertino", "N": "Nocturno"}

clientes = {
    101: {"nombre": "Katya Cecilia", "apellido": "Banda Rosales"},
    102: {"nombre": "Valeria", "apellido": "Aguirre Hernández"}
}

salas = {
    201: {"nombre": "Sala Hidalgo", "cupo": 50},
    202: {"nombre": "Sala Juárez", "cupo": 30}
}

reservaciones = {}
contador_folio = 1001
menu_opciones = {
    "1": "Registrar reservación",
    "2": "Editar nombre de reservación",
    "3": "Consultar reservaciones",
    "4": "Registrar cliente",
    "5": "Registrar sala",
    "6": "Salir"
}


def mostrar_clientes():
    print("\n" + "*" * 80)
    print("**{:^76}**".format("LISTADO DE CLIENTES"))
    print("*" * 80)
    print(f"{'CLAVE'.ljust(8)}{'APELLIDO'.ljust(25)}{'NOMBRE'}")
    print("*" * 80)
    clientes_ordenados = sorted(clientes.items(), key=lambda x: x[1]["apellido"].lower())
    for clave, datos in clientes_ordenados:
        print(f"{str(clave).ljust(8)}{datos['apellido'].ljust(25)}{datos['nombre']}")
    print("*" * 80)


def mostrar_salas():
    print("\n" + "*" * 80)
    print("**{:^76}**".format("LISTADO DE SALAS"))
    print("*" * 80)
    print(f"{'CLAVE'.ljust(8)}{'NOMBRE'.ljust(25)}{'CUPO'}")
    print("*" * 80)
    for clave, datos in salas.items():
        print(f"{str(clave).ljust(8)}{datos['nombre'].ljust(25)}{datos['cupo']}")
    print("*" * 80)


def pedir_numero(mensaje):
    while True:
        valor = input(mensaje + " (C para cancelar): ").strip()
        if valor.upper() == "C":
            return None
        try:
            return int(valor)
        except ValueError:
            print("Debes ingresar un número válido.")


def pedir_fecha(mensaje):
    while True:
        valor = input(mensaje + " (C para cancelar): ").strip()
        if valor.upper() == "C":
            return None
        try:
            fecha = datetime.datetime.strptime(valor, FORMATO_FECHA).date()
            return fecha
        except ValueError:
            print("Formato inválido ingrese la fecha en el formato dd/mm/aaaa ")


def registrar_cliente():
    nuevo_id = max(clientes.keys()) + 1 if clientes else 101

    while True:
        nombre = input("Ingrese nombre del cliente (C para cancelar): ").strip()
        if nombre.upper() == "C":
            print(" Operación cancelada")
            return
        if nombre.replace(" ", "").isalpha():
            break
        print("El nombre solo debe tener letras")

    while True:
        apellido = input("Ingrese apellido del cliente (C para cancelar): ").strip()
        if apellido.upper() == "C":
            print(" Operación cancelada.")
            return
        if apellido.replace(" ", "").isalpha():
            break
        print(" El apellido solo debe tener letras")

    clientes[nuevo_id] = {"nombre": nombre, "apellido": apellido}
    print(f" Se a registrado a cliente con ID {nuevo_id}")


def registrar_sala():
    nuevo_id = max(salas.keys()) + 1 if salas else 201

    while True:
        nombre = input("Ingrese nombre de la sala (C para cancelar): ").strip()
        if nombre.upper() == "C":
            print("Operación cancelada.")
            return
        if nombre:
            break
        print("El nombre de la sala no puede estar vacío ni con espacios en blanco")

    while True:
        valor = input("Ingrese cupo de la sala (C para cancelar): ").strip()
        if valor.upper() == "C":
            print("Operación cancelada")
            return
        try:
            cupo = int(valor)
            break
        except ValueError:
            print("El cupo debe ser un número entero")

    salas[nuevo_id] = {"nombre": nombre, "cupo": cupo}
    print(f"Sala registrada correctamente con ID {nuevo_id}")


def registrar_reservacion():
    mostrar_clientes()
    while True:
        clave_cliente = pedir_numero("Ingrese la clave del cliente:")
        if clave_cliente is None:
            print("Operación cancelada.")
            return
        if clave_cliente in clientes:
            break
        print("Cliente no encontrado")
        mostrar_clientes()

    while True:
        fecha = pedir_fecha("Ingrese la fecha del evento (dd/mm/aaaa):")
        if fecha is None:
            print("Operación cancelada.")
            return
        if fecha > FECHA_ACTUAL + datetime.timedelta(days=1):
            break
        print("La fecha debe ser al menos 2 días después de la fecha actual")

    mostrar_salas()
    while True:
        clave_sala = pedir_numero("Ingrese la clave de la sala:")
        if clave_sala is None:
            print("Operación cancelada.")
            return
        if clave_sala in salas:
            break
        print("Sala indicada no encontrada , intentelo otra vez")
        mostrar_salas()

    ocupados = []
    for folio, reservación in reservaciones.items():
        # Solo nos interesan reservaciones que sean en la misma sala y misma fecha
        if reservación["sala"] == clave_sala and reservación["fecha"] == fecha:
            ocupados.append(reservación["turno"])

    while True:
        print("\nSelecciona un turno (C para cancelar):")
        print("M - Matutino")
        print("V - Vespertino")
        print("N - Nocturno")
        opcion_turno = input("Opción: ").upper()
        if opcion_turno == "C":
            print("Operación cancelada.")
            return
        if opcion_turno in TURNOS:
            turno = TURNOS[opcion_turno]
            if turno not in ocupados:
                break
            else:
                print("Ese turno ya está ocupado elige otro.")
        else:
            print("Opción inválida ingresa solo M, V o N.")

    while True:
        evento = input("Ingrese nombre del evento (C para cancelar): ").strip()
        if evento.upper() == "C":
            print("Operación cancelada.")
            return
        if evento:
            break
        print("El nombre del evento no puede estar vacío.")
    global contador_folio
    folio = contador_folio
    contador_folio += 1
    reservaciones[folio] = {
        "cliente": clave_cliente,
        "sala": clave_sala,
        "fecha": fecha,
        "turno": turno,
        "evento": evento
    }


def editar_reservacion():
    print("\n--- EDITAR NOMBRE DEL EVENTO ---")

    while True:
        fecha_inicio = pedir_fecha("Ingrese fecha de inicio del rango (dd/mm/aaaa):")
        if fecha_inicio is None:
            print("Operación cancelada.")
            return
        fecha_fin = pedir_fecha("Ingrese fecha final del rango (dd/mm/aaaa):")
        if fecha_fin is None:
            print(" Operación cancelada.")
            return
        if fecha_inicio <= fecha_fin:
            break
        print("La fecha de inicio debe ser menor o igual a la fecha final.")

    #Filtrar reservaciones dentro del rango
    reservaciones_rango = {folio: r for folio, r in reservaciones.items() if fecha_inicio <= r["fecha"] <= fecha_fin}
    if not reservaciones_rango:
        print("No hay reservaciones en ese rango de fechas.")
        return

    # Función para mostrar tabla de reservaciones del rango
    def mostrar_tabla_rango():
        print("\n" + "*" * 80)
        print(f"{'FOLIO'.ljust(8)}{'EVENTO'.ljust(35)}{'FECHA'}")
        print("*" * 80)
        for folio, r in reservaciones_rango.items():
            print(f"{str(folio).ljust(8)}{r['evento'].ljust(35)}{r['fecha'].strftime(FORMATO_FECHA)}")
        print("*" * 80)

    mostrar_tabla_rango()

    # Pedir folio a editar
    while True:
        folio_elegido = pedir_numero("Ingrese el folio del evento a modificar:")
        if folio_elegido is None:
            print("Operación cancelada.")
            return
        if folio_elegido in reservaciones_rango:
            break
        print("Debe elegir un folio de la lista mostrada.")
        mostrar_tabla_rango()

    # Pedir nuevo nombre del evento
    while True:
        nuevo_nombre = input("Ingrese nuevo nombre del evento (C para cancelar): ").strip()
        if nuevo_nombre.upper() == "C":
            print("Operación cancelada.")
            return
        if nuevo_nombre:
            break
        print("El nombre del evento no puede estar vacío.")

    reservaciones[folio_elegido]["evento"] = nuevo_nombre
    print(f"Reservación con folio {folio_elegido} actualizada correctamente.")


def consultar_reservaciones():
    while True:
        fecha = pedir_fecha("Ingrese la fecha a consultar (dd/mm/aaaa):")
        if fecha is None:
            print("Operación cancelada.")
            return
        break

    encontrados = [(folio, datos) for folio, datos in reservaciones.items() if datos["fecha"] == fecha]

    print("\n" + "*" * 100)
    print(f"**{'REPORTE DE RESERVACIONES PARA EL DÍA ' + fecha.strftime(FORMATO_FECHA):^96}**")
    print("*" * 100)
    print(f"{'SALA'.ljust(10)}{'CLIENTE'.ljust(35)}{'EVENTO'.ljust(35)}{'TURNO'.ljust(10)}")
    print("*" * 100)

    if not encontrados:
        print("No hay reservaciones en esa fecha.".center(100))

    for folio, datos in encontrados:
        cli = clientes[datos["cliente"]]
        sala = salas[datos["sala"]]
        nombre_cli = f"{cli['apellido']} {cli['nombre']}"
        print(f"{str(datos['sala']).ljust(10)}{nombre_cli.ljust(35)}{datos['evento'].ljust(35)}{datos['turno'].ljust(10)}")

    print("*" * 100)
    print("**{:^96}**".format("FIN DEL REPORTE"))
    print("*" * 100)


while True:
    print("\n--- MENÚ PRINCIPAL ---")
    for key, value in menu_opciones.items():
        print(f"{key}. {value}")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        registrar_reservacion()
    elif opcion == "2":
        editar_reservacion()
    elif opcion == "3":
        consultar_reservaciones()
    elif opcion == "4":
        registrar_cliente()
    elif opcion == "5":
        registrar_sala()
    elif opcion == "6":
        while True:
            confirmar = input("¿Seguro que quieres salir? (S/N): ").strip().lower()
            if confirmar in ("s", "si"):
                print("Gracias por usar el programa, hasta luego")
                exit()
            elif confirmar in ("n", "no"):
                print("Operación cancelada. Regresando al menú.")
                break
            else:
                print("Respuesta inválida. Escribe S o N.")
