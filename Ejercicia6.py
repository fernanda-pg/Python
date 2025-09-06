print("Hola!\n")
nom = input("¿Cual es tu nombre? ")
edad = int(input("\n¿Que edad tienes? "))
sex = input("\nPor ultimo, ¿Cual es tu sexo? ")

print("\n Confirmemos tus datos:\n")
print("tu nombre es {}, tienes {} años de edad y eres {}".format(nom, edad, sex))
res = input("\n Son correctos tus datos? (Escribe Si o No): ")
res.lower

if res=="si":
    print("\nGracias por confirmar :)")

if res=="no":
    print("\nRepetiremos el proceso para corregir el error\n")
    nom = input("\n¿Cual es tu nombre? ")
    edad = int(input("\n¿Que edad tienes? "))
    sex = input("\nPor ultimo, ¿Cual es tu sexo? ")

    print("\n Confirmemos tus datos:\n")
    print("tu nombre es {}, tienes {} años de edad y eres {}".format(nom, edad, sex))
    res = input("\n Son correctos tus datos? (Escribe Si o No): ")
    res.lower

    if res=="si":
        print("\nGracias por confirmar :)")