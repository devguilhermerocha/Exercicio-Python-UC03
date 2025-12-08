temperaturas = [28.5, 30.1, 26.9, 31.8, 27.5, 29.3, 32.0, 25.8]
dias = 0

print("Ao logo dos dias, tiveram essas temperaturas:")
for dia in temperaturas:
    print(dia, end="°C ")
    if dia > 29:
        dias += 1
print(f"\nAnalisado, teve {dias} dias com temperatura acima de 29.0°C")

