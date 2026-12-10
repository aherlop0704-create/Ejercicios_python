usuarios = ["John", "Rosa", "Anabelle", "Carlos", "Miles", "John"]
 
print("John está en la lista ", usuarios.count("John"), " veces")
print("Posición de Miles: ", usuarios.index("Miles"))

if "Carlos" not in usuarios:
    print("Carlos no está")
else:
    print("Carlos si está")

usuarios.reverse()
print("Lista invertida:", usuarios)
 