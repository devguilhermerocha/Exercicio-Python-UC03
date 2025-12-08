numeros = []
soma = 0
for i in range(15, 46):
    if i % 2 != 0:
        numeros.append(i)
        soma += i

print("Somando todos os números ÍMPARES")
print("de 15 a 45, é equivalente:", soma)
