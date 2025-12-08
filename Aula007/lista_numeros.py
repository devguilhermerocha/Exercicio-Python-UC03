numeros = []
quant = int(input("Quantos números são: "))
for i in range(quant):
    numero = int(input(f"Digite o {i+1}° número: "))
    numeros.append(numero)

print("Números adicionado na lista, foram:")
for numero in numeros:
    print(numero, end=" ")