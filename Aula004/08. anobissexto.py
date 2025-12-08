ano = int(input("Digite um ano para saber se é bissexto: "))
if ano % 400 == 0 or ano % 4 == 0 and ano % 100 != 0:
    print(f"{ano} é BISSEXTO!")
else:
    print(f"{ano} NÃO é BISSEXTO!")
    