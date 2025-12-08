matriz1 = [[18, 18, 9, 31],
           [35, 34, 17, 16],
           [0, 17, 35, 11],
           [21, 11, 0, 38]]

matriz2 = [[39, 17, 34, 37],
           [38, 22, 9, 25],
           [33, 7, 1, 26],
           [38, 30, 6, 27]]

matriz_maior = []

for lin in range(4):
    linha = []
    for col in range(4):
        if matriz1[lin][col] >= matriz2[lin][col]:
            linha.append(matriz1[lin][col])

        else:
            linha.append(matriz2[lin][col])
    matriz_maior.append(linha)

print("Primeira matriz:")
for i in range(4):
    print(matriz1[i])

print()
print("Segunda matriz:")
for i in range(4):
    print(matriz2[i])

print()
print("Pegando o número maior das matrizes anteriores: ")
for i in range(4):
    print(matriz_maior[i])



