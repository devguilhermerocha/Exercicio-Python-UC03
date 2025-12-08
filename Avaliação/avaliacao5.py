vendas = [ 
    [1200, 1500, 1000],  # Vendedor A 
    [2100, 1900, 2500],  # Vendedor B 
    [900, 1400, 1100]    # Vendedor C 
]

venda_total = 0
venda_vb = 0

for lin in range(len(vendas)):
    for col in range(len(vendas)):
        venda_total += vendas[lin][col]
        if lin == 1:
            venda_vb += vendas[lin][col]

print(f"A empresa vendeu ao todo: {venda_total:,.2f}")
print(f"O vendedor B vendeu ao todo: {venda_vb:,.2f}")