def push(pila: list[int], elemento: int):
    pila.append(elemento)
    print(f"Elemento '{elemento}' añadido a la pila.")


def pop(pila: list[int]):
    if len(pila) > 0:
        elemento = pila.pop()
        print(f"Elemento extraído: {elemento}")
        return elemento
    else:
        print("No es posible extraer elementos: la pila está vacía.")
        return None


def mostrar(pila: list[int]):
    if len(pila) > 0:
        print("Contenido de la pila:", pila)
    else:
        print("La pila está vacía.")


pila: list[int] = []

push(pila, 1)
push(pila, 2)
push(pila, 3)

mostrar(pila)

pop(pila)

mostrar(pila)

push(pila, 4)
push(pila, 5)

mostrar(pila)

while len(pila) > 0:
    pop(pila)

mostrar(pila)

pop(pila)