nome = input("Digite seu nome: ").strip()
idade = int(input("Digite seu idade: "))
salario = float(input("Digite seu salário: R$"))
estado_c = input("Digite seu estado civil: ").strip()
estado = estado_c[0]

while len(nome) < 3 or idade <= 0 and idade > 150 or salario < 0 or estado != "s" and estado != "c" and estado != "d" and estado != "v":
    if len(nome) < 3:
        print("Nome inválida!")
        nome = input("Digite seu nome: ").strip()
    if idade > 0 and idade > 150:
        print("Idade inválida!")
        idade = int(input("Digite seu idade: "))
    if salario < 0:
        print("Salário inválido!")
        salario = float(input("Digite seu salário: R$"))
    if estado != "s" and estado != "c" and estado != "d" and estado != "v":
        print("Estado civil inválida!?")
        estado_c = input("Digite seu estado civil: ").strip()
        estado = estado_c[0]

print("Cadastro Realizado!")
