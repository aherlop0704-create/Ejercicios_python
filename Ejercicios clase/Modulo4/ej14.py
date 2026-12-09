def enqueue(cola: list, elemento: int):
    cola.append(elemento)
    print(f"Elemento '{elemento}' añadido a la cola.")


def dequeue(cola: list):
    if len(cola) > 0:
        elemento = cola.pop(0)
        print(f"Elemento extraído: {elemento}")
        return elemento
    else:
        print("No es posible extraer elementos: la cola está vacía.")
        return None


def mostrar(cola: list):
    if len(cola) > 0:
        print("Contenido de la cola:", cola)
    else:
        print("La cola está vacía.")


cola = []

enqueue(cola, 1)
enqueue(cola, 2)
enqueue(cola, 3)

mostrar(cola)

dequeue(cola)

mostrar(cola)

enqueue(cola, 4)
enqueue(cola, 5)

mostrar(cola)

while len(cola) > 0:
    dequeue(cola)

mostrar(cola)

dequeue(cola)