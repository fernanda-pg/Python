print("""La ecuacion de segundo grado tiene como base la siguiente ecuacion:
      Ax2 + Bx + c = 0\n""")
print("Antes de introducir los valores, debes recordar que los numeros se introducen con su signo, e caso de ser negativos \n")

from math import sqrt #Libreria con funciones matematicas

a = float(input("introduce el valor de ¨A¨ que es el termino acompañado por la x cuadrada: "))
b = float(input("Ahora el valor de ¨B¨, este es el termino lineal, acompañado por la x: "))
c = float(input("Por ultimo introduce ¨C¨, el valor que se encuentra solo: "))
x1 = 0
x2 = 0
if ((b**2) - (4*a*c)) < 0:
    print("No se pude realizar la operación con raiz de numeros negativos (error)")

else:
      x1 = (-b + sqrt((b**2) - (4*a*c)))/(2*a)
      
      x2 = (-b - sqrt((b**2) - (4*a*c)))/(2*a)
      print("\n El primer resutado posible de la formula general es", x1)
      print("\n El segundo resutado es", x2 )
      print("\n En el primer resutad se trabaja con el signo ¨+¨ mientras que en el segundo se utiliza el signo ¨-¨")

