# ESCENARIO 5 - Gestión de Voltaje en Banco de Baterías
# Código refactorizado

chequeo_baterias = True
voltios = 24.0

muestra = 0
max_muestras = 20

while chequeo_baterias and muestra < max_muestras:

    print(f"Muestra {muestra + 1} - Voltaje: {voltios:.1f} V")

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0

    elif voltios >= 21 and voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2

    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5

    muestra += 1

print("Monitoreo finalizado.")