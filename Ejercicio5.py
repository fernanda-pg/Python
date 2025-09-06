print("Programa para detereminar el promedio de un aumno \n")
print("Primero, intrduce la calificacion optenida en las tres practicas:\n")
P1 = float(input("Calificacion Practica 1 _"))
P2 = float(input("Calificacion practica 2 _"))
P3 = float(input("Calificacion Practica 3 _"))
EP = float(input("\n¿Cual fue tu calificacion optenida en en elxamen parcial:\n "))
EF = float(input("\nPor utimo introduce tu calificacion del examen FINAL: \n"))

PP = ( P1 + P2 +P3 ) / 3
PROM = ( PP + 2*EP + 3*EF ) / 6
 
print("tu caificacion final en la materia es: ", round(PROM, 2))

if PROM >= 7:
    print("¡Felicidades! tu promedio es aprovatorio")
else:
    print("""Lamentamos informarte que tu promedio es insuficiente
          para poder aprovar la materia, comunicate con tu docente 
          para consutar sobre el examen extraordinario """)