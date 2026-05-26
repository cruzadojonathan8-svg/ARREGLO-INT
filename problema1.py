import random

# Función recursiva
def buscar_max_min(lista, i, maximo, minimo):
    if i == len(lista):
        return maximo, minimo

    if lista[i] % 3 == 0:
        if maximo is None or lista[i] > maximo:
            maximo = lista[i]

        if minimo is None or lista[i] < minimo:
            minimo = lista[i]

    return buscar_max_min(lista, i + 1, maximo, minimo)


# Programa principal
n = int(input("Ingrese tamaño del arreglo: "))

arreglo = []

for i in range(n):
    numero = random.randint(10, 9999)
    arreglo.append(numero)

print("Arreglo generado:", arreglo)

maximo, minimo = buscar_max_min(arreglo, 0, None, None)

if maximo is None:
    print("No hay múltiplos de 3 en el arreglo.")
else:
    promedio = (maximo + minimo) / 2

    print("Máximo múltiplo de 3:", maximo)
    print("Mínimo múltiplo de 3:", minimo)
    print("Promedio:", promedio)
