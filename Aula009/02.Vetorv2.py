vetor=[]

for i in range(10):
    numero = int(input(f"Informe o {i+1}° número: "))
    vetor.append(numero)

for i in range(9, -1, -1):
    print(vetor[i], end=" ")
 