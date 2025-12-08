nivel_acesso = input("Qual nivel de acesso: ").lower()
pontuacao = int(input("Qual é sua pontuação: "))

if nivel_acesso == "administrador" or nivel_acesso == "premium":
    if pontuacao >= 750:
        print("Acesso Liberado. Bem-vindo(a)!")
    else:
        print("Acesso Negado: Pontuação insuficiente.")
else:
    print("Acesso Negado: Nível de acesso não autorizado.")
    if pontuacao < 750:
        print("Acesso Negado: Pontuação insuficiente.")



