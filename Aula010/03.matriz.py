from random import randint

matriz = []
for lin in range(4):
    linha = []
    for col in range(4):
        num = randint(0, 25)
        linha.append(num)
    matriz.append(linha)

print(f"\nA QUANTIDADE de números maiores que 10 são: {len(matriz)}")
