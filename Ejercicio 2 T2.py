def suma_recursiva(lista, pInicial, pFinal):
    
    if pInicial == pFinal:
        return lista[pInicial - 1]
    
    return lista[pInicial - 1] + suma_recursiva(lista, pInicial + 1, pFinal)


n = int(input("Ingrese la cantidad de números: "))
lista = []
for i in range(n):
    num = int(input(f"Número {i+1}: "))
    lista.append(num)

pInicial = int(input("Ingrese la posición inicial : "))
pFinal = int(input("Ingrese la posición final : "))

resultado = suma_recursiva(lista, pInicial, pFinal)

print("\nLista:", lista)
print(f"Posición inicial = {pInicial}, Posición final = {pFinal}")
print("Suma:", resultado)