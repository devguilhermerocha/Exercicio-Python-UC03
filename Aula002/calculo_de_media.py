#Informações do aluno usando o input
nome_aluno = input("Qual é o seu nome: ")
primeira_nota = float(input("Qual é a primeira nota? "))
segunda_nota = float(input("Qual é a segunda nota? "))

#calcula a média das notas
media = (primeira_nota + segunda_nota) / 2

print("A média do\033[32m", nome_aluno, "\033[mé:", end=" ")
if media >= 7:
    print(f"\033[32m{media:.1f}pts")
elif media >= 5:
    print(f"\033[33m{media:.1f}pts")
else:
    print(f"\033[31m{media:.1f}pts")
print("\033[m")
