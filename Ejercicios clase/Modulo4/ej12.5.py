def quitar_comas(palabra):
    palabra_final = ""
    for letra in palabra:
        if letra not in ",.¡!¿?":
            palabra_final += letra
    return palabra_final

with open("fechas.csv", "r", encoding="UTF-8") as fichero:
    contenido = fichero.read()

contenido_split = contenido.split()
contenido_split_arreglado = []

for palabra in contenido_split:
    palabra = quitar_comas(palabra)
    if palabra not in ",.¡!¿?":
        contenido_split_arreglado.append(palabra)

print("Texto orgininal:")
print(*contenido_split)
print()

print(f"Total de palabras: {len(contenido_split_arreglado)}")
print()

print("Palabras alfabeticamente:", end=" ")
print(*sorted(contenido_split_arreglado), sep=", ")
print()

palabras_largas=[]
for palabra in contenido_split_arreglado:
    if len(palabra) > 5:
        palabras_largas.append(palabra)

print("Palabras con mas de 5 caracteres:", end=" ")
print(*palabras_largas, sep=", ")
print()