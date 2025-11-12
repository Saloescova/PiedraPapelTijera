import random

def obtener_jugada_usuario():
    elecciones_validas = {"piedra","papel","tijera","salir"}
    
    while True:
      print("-----------------------------------------------------------")
      jugada=input("Elige piedra, papel o tijera (salir para terminar): ")
      print("-----------------------------------------------------------")
      jugada = jugada.strip().lower()

      if jugada in elecciones_validas:
        return jugada
      else:
       print("Ups... esa opción no es válida, intenta nuevamente. ")
       
def determinar_vencedor(usuario, cpu):
    if usuario == cpu:
        return "empate" 
    
    if (usuario == "piedra" and cpu == "tijera") or \
       (usuario == "tijera" and cpu == "papel") or \
       (usuario == "papel" and cpu == "piedra") :
      return "usuario"

    return "cpu"

def iniciar_partida():
    opciones_disponibles = ["piedra","papel","tijera"]
    
    marcador_usuario = 0
    marcador_cpu = 0
    total_rondas = 0
    
    print("------JUEGO: PIEDRA,PAPEL O TIJERA------")
    
    #bucle principal del juego
    while True:
        eleccion_usuario = obtener_jugada_usuario()
        
        if eleccion_usuario == "salir":
            break
        
        eleccion_cpu = random.choice(opciones_disponibles)
        print(f"La computadora eligió: {eleccion_cpu}")
        print("------------------------------------------")
        resultado = determinar_vencedor(eleccion_usuario,eleccion_cpu)
        
        if resultado == "empate" :
            print("Es un empate. ")
        elif resultado == "usuario":
            print("¡Ganaste esta ronda!")
            marcador_usuario += 1
        else:
            print("La computadora gana esta ronda. ")
            marcador_cpu +=1
            
            total_rondas += 1
            
        print("----------------------------------------------------------------")
        print(f"Puntaje -> Tú: {marcador_usuario} | computadora: {marcador_cpu}")
        print("----------------------------------------------------------------")
        
        print("\n--- JUEGO FINALIZADO ---")
        print(f"Rondas jugadas: {total_rondas}")
        print(f"Puntaje final -> Tú: {marcador_usuario} | Computadora: {marcador_cpu}")
        
        if marcador_usuario > marcador_cpu:
            print("¡Felicidades! Ganaste el juego completo ")
        elif marcador_cpu > marcador_usuario:
            print("La computadora ganó esta vez. ¡Sigue practicando! ")
        else: 
            print("Fue un empate total, buena partida. ")
            
            
#Ejecutar el juego
iniciar_partida()
      
            
        
        
    
        