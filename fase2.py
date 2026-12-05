sistema_activo = True
temperatura = 80
while sistema_activo: 
    if temperatura > 130: 
        print("ALERTA CRÍTICA: Parada de emergencia") 
        sistema_activo = False 
    elif temperatura > 121: 
        print("Estado: Enfriamiento activo") 
        temperatura -= 3
    elif temperatura >= 115 and temperatura <= 121: 
        print("Estado: Fase estable de esterilización") 
        temperatura += 0.25
    else:
        print("Estado: Calentando autoclave") 
        temperatura += 2
         