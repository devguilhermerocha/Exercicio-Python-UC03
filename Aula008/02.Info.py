nome = input("Informe seu nome: ").strip()
senha = input("Informe uma senha: ").strip()
while True:
    if nome == senha:
        print("Senha Inválida!")
        senha = input("Informe uma senha: ").strip()
    else:
        break
print("Cadastro realizado com sucesso!")