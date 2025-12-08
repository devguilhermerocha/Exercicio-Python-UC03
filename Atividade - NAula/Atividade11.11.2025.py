senha_certa = 0
while senha_certa == 0:
    senha = input("Crie uma senha: ")
    num = 0
    maior = 0
    for letra in senha:
        if letra >= "A" and letra  <= "Z":
            maior = 1
        if letra >= "0" and letra <= "9":
            num = 1
    if num == 1 and maior == 1:
        senha_certa = 1
        print("Senha CADASTRADA COM SUCESSO!!!")
    else:
        if num == 0:
            print("Falta um número!")
        elif maior == 0:
            print("Falta uma letra minuscula!")
        else:
            print("Falta tudo")
    




        