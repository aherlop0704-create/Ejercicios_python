estudiantes = {
    "estudiante1": {
        "nombre": "Ana",
        "apellidos": "García López",
        "edad": 20,
        "nota_final": 8.5
    },
    "estudiante2": {
        "nombre": "Juan",
        "apellidos": "Martínez Pérez",
        "edad": 22,
        "nota_final": 7.2
    },
    "estudiante3": {
        "nombre": "Lucía",
        "apellidos": "Sánchez Ruiz",
        "edad": 21,
        "nota_final": 9.1
    },
    "estudiante4": {
        "nombre": "Carlos",
        "apellidos": "Fernández Gómez",
        "edad": 23,
        "nota_final": 6.8
    }
}

for estudiante in estudiantes.values():
    print(f"Nombre: {estudiante["nombre"]}, {estudiante["apellidos"]}. Edad: {estudiante["edad"]}. Nota: {estudiante["nota_final"]}")
    print("-----------------------------------------------------------")

print("")
print("Estudiante nuevo añadido")
print("")

estudiantes["estudiante5"] = {
        "nombre": "Antonio",
        "apellidos": "Hernández López",
        "edad": 21,
        "nota_final": 10.0
    }
for estudiante in estudiantes.values():
    print(f"Nombre: {estudiante["nombre"]}, {estudiante["apellidos"]}. Edad: {estudiante["edad"]}. Nota: {estudiante["nota_final"]}")
    print("-----------------------------------------------------------")

print("")
print("Estudiante eliminado")
print("")

del(estudiantes["estudiante3"])
for estudiante in estudiantes.values():
    print(f"Nombre: {estudiante["nombre"]}, {estudiante["apellidos"]}. Edad: {estudiante["edad"]}. Nota: {estudiante["nota_final"]}")
    print("-----------------------------------------------------------")

print("")
print("Nota modificada")
print("")

estudiantes["estudiante1"]["nota_final"] = 0
for estudiante in estudiantes.values():
    print(f"Nombre: {estudiante["nombre"]}, {estudiante["apellidos"]}. Edad: {estudiante["edad"]}. Nota: {estudiante["nota_final"]}")
    print("-----------------------------------------------------------")