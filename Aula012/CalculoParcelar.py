def calcular_parcelamento(valor, meses):
    if 1 <= meses <= 4:
        print(f"Sem Juros! Valor a pagar é: R${valor:,.2f}")
        
    elif 5 <= meses <= 8:
        juros = valor *0.06
        valor_final = valor + juros
        print(f"Considerando o valor de: R${valor:,.2f}")
        print(f"Com juros de 6%! O valor final: R${valor_final:,.2f}")
        print(f"Com {meses} parcelas, cada parcelar ficará: R${valor_final/meses:,.2f}")

    elif 9 <= meses <= 12:
        juros = valor *0.12
        valor_final = valor + juros
        print(f"Considerando o valor de: R${valor:,.2f}")
        print(f"Com juros de 12%! O valor final: R${valor_final:,.2f}")
        print(f"Com {meses} parcelas, cada parcelar ficará: R${valor_final/meses:,.2f}")

    else:
        if meses > 12:
            print("Parcela Inválida! Mais de 12 meses.")
        else:
            print("Parcela inválida! Menos de 1 mês.")

valor = float(input("Informe o valor do produto: R$"))
parcela = int(input("Informe quantos meses foi parcelado: "))
calcular_parcelamento(valor, parcela)
