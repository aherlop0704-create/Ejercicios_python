numeros = list(range(1,11))
 
cuadrados = [x**2 for x in numeros]
 
pares = [x for x in numeros if x % 2 == 0]
 
mayores_5 = [x for x in numeros if x > 5]
 
cubos_impares = [x**3 for x in numeros if x % 2 != 0]

print(cuadrados)
print(pares)
print(mayores_5)
print(cubos_impares)