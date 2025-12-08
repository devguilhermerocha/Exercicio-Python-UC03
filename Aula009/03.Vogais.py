nome = input("Informe seu nome: ").lower()
vogais = 0
for i in range(len(nome)):
    if nome[i] == "a" or nome[i] == "e" or nome[i] == "i" or nome[i] == "o" or nome[i] == "u":
        vogais += 1
print(f"Seu nome tem {vogais} vogais")
