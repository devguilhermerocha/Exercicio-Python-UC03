meses = ["Janeiro", "Fervereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
temperaturas = []
media = 0

print("Qual foi a temperatura em celsos(°C) no mês:")
for temperatura in range(12):
    temperaturas.append(float(input(f"{meses[temperatura]}: ")))
    media += temperaturas[temperatura]

print("-="*10)
print("ANALISANDO...")
print("-="*10)
print(f"A média da temperatua do ano foi:\n{media/12:.1f}\n")
print("Meses com temperatura a cima média:")

for temp in range(12):
    if temperaturas[temp] >= (media / 12):
        print(f"{meses[temp]} com {temperaturas[temp]}°C")

