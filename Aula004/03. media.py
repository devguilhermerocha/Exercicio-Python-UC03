nota1 = float(input("Digite a primeira nota do aluno: "))
nota2 = float(input("Digite a segunda nota do aluno: "))
media = (nota1 + nota2) / 2 
if media >= 7:
    print("APROVADO!")
elif media >= 5:
    print("RECUPERAÇÃO!")
else:
    print("REPROVADO!")
print(f"A média foi de {media:.2f}pts")
