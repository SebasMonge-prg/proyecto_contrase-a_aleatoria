
import random
import string 

print ("Estimado usuario, bienvenido al programa de generación de contraseñas")
print ("Autor: Sebastian Monge")
print ("para iniciar ingrese los siguientes datos:")

nombre= input("ingrese su nombre"). upper()

print ("Hola!",nombre, "bienvenido")

while True:
    try:
           edad= int(input("ingrese su edad"))

           if edad >= 0:
              break
           else: 
                print ("error: no puede ingresar números negativos")
                
    except ValueError:
        print("Error, ingrese solo números enteros")

print("usted tiene", edad, "años") 

if edad < 18:
    print ("debe ser mayor de edad")
else:
    print ("puede continuar")   
    
    while True:
        print ("MENÚ PRINCIPAL")
        print ("1. Generar contraseña añeatoria")
        print ("2. Crear contraseña personalizada")
        print ("3. validar una contraseña")
        print ("4. mostrar reglas de seguridad")
        print ("5. salir del programa")
        
        opcion= input ("seleccione una opcion")
        
        if opcion == "1":
           print ("GENERADOR DE CONTRASEÑAS")
           
           
           while True:
               try:
                   longitud= int(input("Ingrese la longitud de su contraseña"))
                   
                   if longitud >= 8:
                       break
                   else:
                       print("La contraseña debe tener mínimo 8 caracteres")
                       
               except ValueError:
                    print("Ingrese solo números")
                    
                    
                    
           mayusculas = random.choice(string.ascii_uppercase)
           minusculas = random.choice(string.ascii_lowercase)
           numeros = random.choice(string.digits)
           simbolos = random.choice(string.punctuation)
           
           caracteres = string.ascii_letters + string.digits + string.punctuation
           
           contraseña = [mayusculas, minusculas, numeros, simbolos]
           
           for i in range(longitud - 4):
               contraseña.append(random.choice(caracteres))
               
           random.shuffle(contraseña)
           
           contraseña = "".join(contraseña)
           
           print("su contraseña generada es:", contraseña)
           
        
        