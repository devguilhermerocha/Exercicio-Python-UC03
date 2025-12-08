from random import randint

matriz = []
for lin in range(4):
    linha = []
    for col in range(4):
        num = randint(0, 25)
        linha.append(num)
    matriz.append(linha)

valores = []
print(f"Os números maiores que 10 são:", end = " ")
for lin in range(4):
    for col in range(4):
        valor = matriz[lin][col]
        if valor >= 10:
            print(valor, end=" ")
            valores.append(valor)

print(f"\nA QUANTIDADE de números maiores que 10 são: {len(valores)}")
