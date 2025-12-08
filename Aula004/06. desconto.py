valor = float(input("Qual o valor total da comprar? "))
print('''[1] - À Vista
[2] - Cartão de Crédito
[3] - Parcelado''')
pagamento = int(input("Qual é o método de pagamento? "))

if pagamento == 1:
    desconto = valor * 0.1
    print(f"Com desconto 10% o valor a ser pago é R${valor-desconto:,.2f}")
    
elif pagamento == 2:
    print(f"O valor a ser pago é R${valor:,.2f}")

elif pagamento == 3:
    desconto = valor * 0.05
    print(f"Com desconto de 5% o valor a ser pago é R${valor-desconto:,.2f}")

else: 
    print("Metodo de pagamento invalido!")
    