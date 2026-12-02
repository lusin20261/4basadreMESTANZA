print("*******************************")
print("BIENVENIDO A MI CALCULADORA")
print("*******************************")

while True:
    print("")
    print("¿Qué operación quieres realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. divición")
    print("4. multiplicación")
    print("5. salir")
    print("---------------------------")

opción = input("Elige una opción: ")

if opción == "1": 
  num1 = input("ingresa el primer numero: ")
  num1 = int(num1)
  num2 = input("ingresa el segundo numero: ")
  num2 = int(num2) 
  print("El resultado de la suma es:", num1 + num2)

elif opción == "2": 
   num1 = input("ingresa el primer numero: ")
   num1 = int(num1)
   num2 = input("ingresa el segundo numero: ")
   num2 = int(num2) 
   print("El resultado de la resta es:", num1 - num2)

elif opción == "3":
   num1 = input("ingresa el primer numero: ")
   num1 = int(num1)
   num2 = input("ingresa el segundo numero: ")
   num2 = int(num2)
   print("El resultado de la divición:", num1 / num2)

elif opción == "4":
   num1 = input("ingresa el primer numero: ") 
   num1 = int(num1) 
   num2 = input("ingresa el segundo numero: ")
   num2 = int(num2)
   print("El resultado de la multiplicación")

elif opción == "5":
   print("¡Gracias por usar la calculadora!")
   break

else:
   print

