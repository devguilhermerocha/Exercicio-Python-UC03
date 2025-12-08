from random import randint

matriz = []
for lin in range(4):
    linha = []
    for col in range(4):
        num = randint(0, 25)
        linha.append(num)
    matriz.append(linha)

print(f"Quantidade de linhas: {len(matriz)}")
print(f"Quantidade de colunas: {len(matriz[0])}")
for i in range(len(matriz)):
    print(matriz[i])

if len(matriz) == len(matriz[0]):
    print("A MATRIZ É QUADRADA!")
else:
    print("A MATRIZ NÃO É QUADRADA!")