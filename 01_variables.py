# Variables
my_string_variable = "My String variable"
print (my_string_variable)

my_int_varibale = 5
print (my_int_varibale)

my_int_to_string_variable = str(my_int_varibale)
print (my_int_to_string_variable)
print (type(my_int_to_string_variable))

my_bool_variable = False
print (my_bool_variable)

# Concatenacion de variables en un print 
print(my_string_variable, str(my_int_varibale), my_bool_variable)

print ("Este es el valor de : ", my_bool_variable)#Es importante usar la coma para separar el texto de la variable en un print,
# de lo contrario se producirá un error de sintaxis.


#Funciones del sistemas 
print (len(my_string_variable)) #len() es una función que devuelve la longitud de una cadena de texto
print (type(my_string_variable)) #type() es una función que devuelve el tipo de dato de una variable
print (len (my_string_variable))

# Vaiables en una sola linea
name, surname, alias, age = "Mario", "Duran","Mario",24
print ("Me llamo ", name, surname, "mi alias es ", alias, "y tengo ", age, "años")
# Es importante tener en cuenta que las variables deben tener un nombre único y no pueden contener espacios ni caracteres especiales,
#  excepto el guion bajo (_). Además, las variables son sensibles a mayúsculas y minúsculas, lo que significa que
#  "my_variable" y "My_Variable" son consideradas variables diferentes.

#Cuidado de usar esta sintaxis por que se puede volver mas dificil cambiar el orden de las variables o agregar nuevas variables 
# en el futuro, lo que puede llevar a errores si no se actualizan todas las partes del código que hacen referencia a estas variables.

# Input de variables
name = input("what is your name?")
age = input("what is your age?")
print ("my name is :",name)
print ("my age is :",age)

# Cmabiamos su tipo 
name = 24
age = "Mario"
print (name)
print (age)

# Forzamos el tipo 
address: str = "Mi direccion"
address = 32
address = True
address = 1.2
print (type(address))
# En Python, las variables son dinámicamente tipadas, lo que significa que no es necesario declarar el tipo de dato de una variable 
# antes de asignarle un valor.}
# Sin embargo, es posible forzar el tipo de una variable utilizando anotaciones de tipo,
#  aunque esto no impide que la variable pueda cambiar de tipo posteriormente.

