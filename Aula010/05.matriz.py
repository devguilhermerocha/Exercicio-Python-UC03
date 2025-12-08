from random import randint

matriz = []
for col in range(5):
    linha = []
    for lin in range(5):
        num = randint(0, 40)
        linha.append(num)
    matriz.append(linha)

print("Numa matriz 5X5 pode ter números repetidos!")
print("Esses números podem váriar entre 0 e 40!")
escolhido = int(input("Qual número você escolhe: "))
resultado = False
pos = []

for lin in range(5):
    for col in range(5):
        encontrei = matriz[lin][col]
        if encontrei == escolhido:
            resultado = True
            lista = [lin, col]
            pos.append(lista)

if resultado == False:
    print(f"\nNENHUM NÚMERO CONDIZ COM O {escolhido}, OBSERVE:")
else:
    print(f"\nO NÚMERO {escolhido} FOI ENCONTRADO! NA POSIÇÃO:")
    print(f"{pos}")
    print(f"OBSERVE:")

for i in range(5):
    print(matriz[i])
