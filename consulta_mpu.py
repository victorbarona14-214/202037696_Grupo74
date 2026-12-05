registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": [0x00, 0x40],
        "sampling_rate": 1000
    }
}

print("CONSULTA DE REGISTROS MPU6050")

intentos = 0
max_intentos = 3

while intentos < max_intentos:

    consulta = input(
        "\nIngrese una dirección hexadecimal o nombre de registro: "
    ).upper()

    encontrado = False

    if consulta in registro_mpu:
        print("\nRegistro encontrado:")
        print(registro_mpu[consulta])
        encontrado = True

    else:
        for direccion, datos in registro_mpu.items():
            if datos["register_name"].upper() == consulta:
                print("\nRegistro encontrado:")
                print(datos)
                encontrado = True
                break

    if not encontrado:
        print("\nRegistro no encontrado.")

    intentos += 1

print("\nLímite de consultas alcanzado. Programa finalizado.")