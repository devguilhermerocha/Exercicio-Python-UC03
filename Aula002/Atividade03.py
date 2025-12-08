'''Faça um programa em python que peça ao usuário a distância percorrida em 
uma viagem (KM), e o consumo do seu veículo (KM/L).
-calcule e imprima quantos litros de combustível foram gasto.
-O custo gasto com combustível, leve em consideração o preço 6.48'''

#informações
viagem = float(input("A viagem a ser percorrida tem quantos KM: "))
consumo = float(input("Seu carro faz quantos KM por LITRO: "))
litros = 6.48
litros_gasto = viagem / consumo
valor_gasto = litros_gasto * litros
print("Na viagem de", viagem, "KM vai ser gastos", litros_gasto, "Litros de combustível!")
print(f"Logo vai custar R${valor_gasto:.2f}!")
