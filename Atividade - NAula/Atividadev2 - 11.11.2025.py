import os

def lc():
    os.system("cls" if os.name == "nt" else "clear")


senha_cadastrada = None
while True:
    senha = input("Crie uma senha: ")
    maior = 0
    numero = 0
    lc()

    if len(senha) >= 8:
        if senha.isalnum() == False:
            for letra in senha:
                if letra.isupper() == True:
                    maior = 1
                if letra.isnumeric() == True:
                    numero = 1
            if maior == 1 and numero == 1:
                print("SENHA CADASTRADA!!!")
            else:
                if maior == 0:
                    print("Falta Uma letra maiuscula")
                if numero == 0:
                    print("Falta Um número")
        else:
            print("Falta um caracter especial! Ex: %#@+_")
    else:
        print("A senha deve ter 8 caracteres!")
        
    if maior == 1 and numero == 1:
        senha_cadastrada = senha
        break