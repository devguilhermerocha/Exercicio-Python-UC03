numeros = []
maior = 0
for i in range(5):
    numero = int(input(f"Digite o {i+1}° número: "))
    numeros.append(numero)
    if numero > maior:
        maior = numero

print("Números adicionado na lista, foram:")
for numero in numeros:
    print(numero, end=" ")

print(f"\nO maior número foi: {maior}")

