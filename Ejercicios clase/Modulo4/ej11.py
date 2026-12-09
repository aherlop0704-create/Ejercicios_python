usuarios = {
    "usuario1": {
        "nombre": "anabel",
        "email": "anabel@zoho.eu",
        "edad": 22
    },
    "usuario2": {
        "nombre": "luis",
        "email": "luis@proton.com",
        "edad": 25
    },
    "usuario3": {
        "nombre": "maria",
        "email": "maria@proton.com",
        "edad": 21
    }
}


with open("usuarios.txt", "w") as fichero:
    for usuario in usuarios.values():
        linea = f"Usuario: {usuario['nombre'].title()} | Email: {usuario['email']} | Edad: {usuario['edad']}\n"
        fichero.write(linea)
    print("Archivo guardado correctamente")

with open("usuarios.txt", "r") as fichero:
    contenido = fichero.read()
    print(contenido)