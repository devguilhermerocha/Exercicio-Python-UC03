frases = ["Você estava na cena do crime no momento da ocorrência?", "Você teve contato com a vítima no dia do crime?", "Você é amigo ou conhecido da vítima?", "Você tinha alguma desavença, rancor ou motivo de discórdia com a vítima?", "Você mora próximo (em um raio de 500 metros) da vítima?", "Você foi visto com uma arma na cena do crime ou em suas imediações no momento do crime?"]
pts = 0

for i in range(6):
    print(frases[i])
    opcao = str(input("SIM [S] / NÃO [N]: ")).upper()
    if opcao[0] == "S":
        pts += 1

if pts == 0 or pts == 1:
    print("Você é INOCENTE!")
elif pts == 2 or pts == 3:
    print("Você é SUSPEITO!")
else:
    print("Você é CULPADO!")
