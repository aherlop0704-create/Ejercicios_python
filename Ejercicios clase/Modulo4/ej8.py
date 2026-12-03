notas = [6, 3, 10, 8, 7]

print("Notas:")
for nota in notas:
    print(nota)

media = sum(notas)/len(notas)
print(f"Nota media: {media}")

print(f"Nota máxima: {max(notas)}")
print(f"Nota mínima: {min(notas)}")

notas.append(0)

print(f"Lista ordendada: {sorted(notas)}")
