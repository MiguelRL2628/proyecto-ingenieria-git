incidencias = []

def registrar_incidencia(descripcion):
    incidencias.append(descripcion)
    print("Incidencia registrada correctamente")

def mostrar_incidencias():
    print("\n--- LISTA DE INCIDENCIAS ---")

    for i, incidencia in enumerate(incidencias, 1):
        print(i, "-", incidencia)

registrar_incidencia("Falla en el servidor")
registrar_incidencia("Problema de conexión")

mostrar_incidencias()

def buscar_incidencia(palabra):
    print("\n--- BUSCAR INCIDENCIA ---")

    encontrado = False

    for incidencia in incidencias:
        if palabra.lower() in incidencia.lower():
            print(incidencia)
            encontrado = True

    if not encontrado:
        print("No se encontró ninguna incidencia")
        
        buscar_incidencia("servidor")