# ESCENARIO 4 - Analizador de Redes Eléctricas Trifásicas
# Eastron SDM630
# Script de consulta segura utilizando .get()

power_sdm = {
    "0x00": {
        "register_name": "Voltaje L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0
    },

    "0x06": {
        "register_name": "Corriente L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0
    },

    "0x46": {
        "register_name": "Frecuencia de red",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0
    }
}

max_consultas = 4
contador = 0

while contador < max_consultas:

    print("\n--- CONSULTA DE REGISTROS SDM630 ---")
    consulta = input(
        "Ingrese dirección (0x00, 0x06, 0x46), "
        "nombre del registro o 'salir': "
    ).strip()

    if consulta.lower() == "salir":
        print("Consulta finalizada por el usuario.")
        break

    # Buscar primero por dirección hexadecimal
    registro = power_sdm.get(consulta.lower())
    direccion = consulta.lower() if registro is not None else None

    # Si no se encontró, buscar por nombre del registro
    if registro is None:
        for clave, datos in power_sdm.items():
            nombre = datos.get("register_name", "")

            if nombre.lower() == consulta.lower():
                registro = datos
                direccion = clave
                break

    # Mostrar resultado
    if registro is not None:
        print("\nRegistro encontrado")
        print("Dirección:", direccion)
        print("Nombre:", registro.get("register_name"))
        print("Fase:", registro.get("phase"))
        print("Formato:", registro.get("data_format"))
        print("Umbral de alarma:", registro.get("alarm_threshold"))

    else:
        print("\nError controlado: el registro ingresado no existe.")

    contador += 1

print("\nFin del programa.")