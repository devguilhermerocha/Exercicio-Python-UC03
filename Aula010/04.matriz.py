matriz = []
for linha in range(5):
    linhas = [] 
    for coluna in range(5):
        if linha == coluna:
            linhas.append(1)
        else:
            linhas.append(0)
    matriz.append(linhas)

for i in range(5):
    print(matriz[i])
