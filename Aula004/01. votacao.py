idade = int(input("Qual é a sua idade? "))

if 18 <= idade <= 69:
    print("É obrigado a votar!")
    
elif idade == 16 or idade == 17 or idade >= 70:
    print("O voto é opcional!")
    
else:
    print("Não pode votar!")
