temperaturas = (15, -1, 21, 3, 20, 6, 18, 0, 23, 11)

maximas = []
minimas = []

for i in range(len(temperaturas)):
    if i % 2 == 0:
        maximas.append(temperaturas[i])
    else:
        minimas.append(temperaturas[i])

media_maximas = sum(maximas) / len(maximas)
media_minimas = sum(minimas) / len(minimas)

print("Temperaturas máximas:", maximas)
print("Temperaturas mínimas:", minimas)
print("Media de máximas:", media_maximas)
print("Media de mínimas:", media_minimas)