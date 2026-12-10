temperaturas = [10, 15, 20, 25, 30, 35]

def conversion (celsius: float):
    return (celsius * 9/5) + 32

convertidas = list(map(conversion, temperaturas))

print(temperaturas)
print(convertidas)