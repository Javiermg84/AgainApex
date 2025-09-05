from jinja2.filters import do_join

'''
#NUMERO PAR O IMPAR

num = 4

if num%2==0:
    print("el numero es par")
else:
    print("el numero no es par")


#Palindromo

palabra = "radar"
palabra2 = "ojo"
palabra3 = "prueba"

if palabra == palabra[::-1]:
    print("es un palindromo")
else:
    print("no es un palindromo")

if palabra3 == palabra3[::-1]:
    print("es un palindromo")
else:
    print("no es un palindromo")

#LISTAS

#SOLO LOS NUMEROS PARES DE UNA LISTA
my_list = [1,2,3,4,5,6,7,8]
pares = []
impares = []

for i in my_list:
    if i%2==0:
        pares.append(i)
    else:
        impares.append(i)
print("los numers pares son: ", pares)
print(impares)

#ORDENAR LISTAS

desordenada = [6,4,8,7,3,5,2]
ordenada = []


ordenada.append(sorted(int(i) for i in desordenada))
print(ordenada)


#TEMPERATURE CONVERTER

tempScale = input("write the scale that you want to convert (C or F): ")
tempNum = int(input("write the number of the temperature: "))


if tempScale == "C":
    c_to_f = (tempNum * 1.8) + 32
    print("temperature in F is: ", c_to_f)
elif tempScale == "F":
    f_to_c = (tempNum - 32) / 1.8
    print("temperature in C is: ", f_to_c)
else:
    print("the scale is not the correct one")
'''



