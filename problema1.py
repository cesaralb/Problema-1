import random

def promedio_multiplos_3(lista, posicion, mayor, menor):
    if posicion == len(lista):
        if mayor == -1:
            return -1
        return (mayor + menor) / 2

    numero = lista[posicion]

    if numero % 3 == 0:
        if numero > mayor:
            mayor = numero
        if numero < menor:
            menor = numero

    return promedio_multiplos_3(lista, posicion + 1, mayor, menor)


tamaño = int(input("Ingrese el tamaño del arreglo: "))

numeros = []

for i in range(tamaño):
    numero = random.randint(10, 9999)
    numeros.append(numero)

print("Arreglo generado:")
print(numeros)

resultado = promedio_multiplos_3(numeros, 0, -1, 10000)

if resultado == -1:
    print("No hay números múltiplos de 3 en el arreglo.")
else:
    print("El promedio entre el mayor y menor múltiplo de 3 es:", resultado)