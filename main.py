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