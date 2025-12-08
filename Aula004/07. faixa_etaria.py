idade = int(input("Qual é a sua idade: "))
if 0 <= idade <= 12:
    print("Você é Criança!")
elif 13 <= idade <= 17:
    print("Você é Adolecente!")
elif 18 <= idade <= 25:
    print("Você é Adulto Jovem!")
elif 26 <= idade <= 59:
    print("Você é Adulto Pleno!")
elif idade >= 60:
    print("Você é Idoso!")
else:
    print("Idade Inválida!!!")
