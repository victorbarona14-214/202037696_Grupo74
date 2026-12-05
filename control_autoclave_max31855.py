"""Control de temperatura para autoclave con sensor MAX31855- AndresCapera"""

import time


TEMP_MIN_OPTIMA = 121.0
TEMP_MAX_OPTIMA = 125.0


def monitorear_autoclave(temperatura: float) -> None:
    """Evalua una lectura termica y muestra la accion de control."""
    if temperatura < TEMP_MIN_OPTIMA:
        print(
            f"[ALERTA] Lectura: {temperatura:.1f} C - "
            "Calefactor ACTIVADO."
        )
    elif temperatura > TEMP_MAX_OPTIMA:
        print(
            f"[ALERTA CRITICA] Lectura: {temperatura:.1f} C - "
            "Valvula de seguridad ACTIVADA."
        )
    else:
        print(
            f"[ESTADO NOMINAL] Lectura: {temperatura:.1f} C - "
            "Temperatura dentro de rango."
        )


def ejecutar_simulacion_sensor(lecturas_simuladas: list[float]) -> None:
    """Ejecuta una secuencia de lecturas termicas simuladas."""
    print("=== INICIANDO SISTEMA DE CONTROL AUTOCLAVE MAX31855 ===")
    for idx, lectura in enumerate(lecturas_simuladas, start=1):
        print(f"Muestra #{idx}:", end=" ")
        monitorear_autoclave(lectura)
        time.sleep(0.2)
    print("=== SIMULACION FINALIZADA CON EXITO ===")


if __name__ == "__main__":
    muestras_temp = [115.5, 120.0, 122.5, 124.0, 126.8, 130.2, 123.0]
    ejecutar_simulacion_sensor(muestras_temp)
