while True:
    saltos = []
    nome = input("\nInforme seu nome: ")
    media = 0
    if len(nome) != 0:
        print("-="*10)
        for jump in range(5):
            saltos.append(float(input(f"{jump+1}° Salto(M): ")))
            media += saltos[jump]
        print("-="*10)
        print("Resultado final:")
        print("Atleta:", nome)
        print("Saltos:", saltos)
        print("Média dos Saltos:", media / 5)
    else:
        print("Nenhum nome inserido!")
        break
