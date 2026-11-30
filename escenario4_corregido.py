"""Mapa de registros del analizador de redes eléctricas SDM630."""

POWER_SDM = {
    "0x00": {
        "register_name": "Voltaje L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0,
    },
    "0x06": {
        "register_name": "Corriente L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0,
    },
    "0x46": {
        "register_name": "Frecuencia de red",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
    },
}


if __name__ == "__main__":
    print(POWER_SDM)
