saldo = 5259.25
saque = float(input("Digite o valor para sacar: "))
if saque <= saldo and saque > 0:
    print(f"Saldo restante! R${saldo-saque:,.2f}")
    print("Saque realizado com SUCESSO!")
else:
    if saque <= 0:
        print("Valor de saque INVÁLIDO!")
    else:
        print("Saldo Inválido!")