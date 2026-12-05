"""Mapa de registros y consulta segura para sensor BME680 (I2C) - AndresCapera"""


MAPA_BME680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}

NOMBRES_REGISTRO = {
    "configuracion de filtro": "0x60",
    "control de gas": "0x61",
    "datos de humedad": "0x62",
}

MAX_INTENTOS = 5


def consultar_registros() -> None:
    """Permite consultar registros por direccion hexadecimal o nombre."""
    print("CONSULTA DEL MAPA DE REGISTROS BME680")
    print("Direcciones validas: 0x60, 0x61, 0x62")
    print("Tambien puede escribir el nombre del registro.")

    for intento in range(1, MAX_INTENTOS + 1):
        consulta = input(f"Consulta {intento}/{MAX_INTENTOS}: ").strip()
        direccion = NOMBRES_REGISTRO.get(
            consulta.lower(), consulta.upper()
        )
        registro = MAPA_BME680.get(direccion)

        if registro is not None:
            print(f"\nRegistro encontrado: {direccion}")
            for parametro, valor in registro.items():
                print(f"  {parametro}: {valor}")
            break
        print("Consulta no valida. Verifique la direccion o el nombre.")
    else:
        print("Se alcanzo el maximo de intentos. Programa finalizado.")


if __name__ == "__main__":
    consultar_registros()
```[cite: 13, 18]

Con eso quedan cubiertos los módulos de la **Tarea 2** y la **Tarea 3** dentro del repositorio y la evidencia de commits lista para el informe[cite: 3, 18, 28].
