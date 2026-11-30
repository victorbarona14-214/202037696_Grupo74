
"""Consultar los registros del analizador de redes eléctricas SDM630."""

from escenario4_corregido import POWER_SDM

MAX_CONSULTAS = 4


def buscar_registro(consulta):
    """Buscar un registro por dirección hexadecimal o nombre."""
    consulta = consulta.strip().lower()
    registro = POWER_SDM.get(consulta)

    if registro is not None:
        return consulta, registro

    for clave, datos in POWER_SDM.items():
        nombre = datos.get("register_name", "")

        if nombre.lower() == consulta:
            return clave, datos

    return None, None


def consultar_sdm630():
    """Ejecutar el sistema interactivo de consulta de registros."""
    contador = 0

    while contador < MAX_CONSULTAS:
        print("\n--- CONSULTA DE REGISTROS SDM630 ---")
        consulta = input(
            "Ingrese dirección (0x00, 0x06, 0x46), "
            "nombre del registro o 'salir': "
        ).strip()

        if consulta.lower() == "salir":
            print("Consulta finalizada por el usuario.")
            break

        direccion, registro = buscar_registro(consulta)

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


if __name__ == "__main__":
    consultar_sdm630()
