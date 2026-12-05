# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico
monitoreo=True
nivel=12  # valor inicial de ejemplo
ciclos=1 # limite de iteraciones

while monitoreo and ciclos>0:
    if nivel==0 or nivel==100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5
    elif nivel >= 15 and nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2
    elif nivel > 85:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4

        ciclos-=1
    