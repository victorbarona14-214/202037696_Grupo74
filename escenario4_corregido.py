# ESCENARIO 4 - Analizador de Redes Eléctricas Trifásicas
# Eastron SDM630
# Diccionario anidado corregido

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0
    },

    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0
    },

    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0
    }
}

print(power_sdm)