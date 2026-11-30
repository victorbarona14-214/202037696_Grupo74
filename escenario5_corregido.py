"""Simulación de gestión de voltaje en un banco de baterías."""

MAX_MUESTRAS = 20
VOLTAJE_CRITICO = 30.0
VOLTAJE_MINIMO = 21.0
VOLTAJE_MAX_FLOTACION = 27.5


def monitorear_baterias(voltios=24.0):
    """Simular el monitoreo y las protecciones del banco de baterías."""
    chequeo_baterias = True
    muestra = 0

    while chequeo_baterias and muestra < MAX_MUESTRAS:
        print(f"Muestra {muestra + 1} - Voltaje: {voltios:.1f} V")

        if voltios > VOLTAJE_CRITICO:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < VOLTAJE_MINIMO:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif VOLTAJE_MINIMO <= voltios <= VOLTAJE_MAX_FLOTACION:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5

        muestra += 1

    print("Monitoreo finalizado.")


if __name__ == "__main__":
    monitorear_baterias()
