numeros = []
par = []
impar = []

for num in range(10):
    numero = int(input(f"Informe {num+1}° Número: "))
    numeros.append(numero)
    if numero % 2 == 0:
        par.append(numero)
    else:
        impar.append(numero)

print(f"Os números escolhidos foram: {numeros}")
print(f"Os números par são: {par}")
print(f"Os números impar são: {impar}")

