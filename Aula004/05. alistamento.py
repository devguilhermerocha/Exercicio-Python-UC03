print("Alistamento Militar")
sexo = str(input("Qual é seu sexo [M]masculino ou [F]Feminino")).upper()
altura = float(input("Qual é sua altura? em metros[m]: "))
if sexo[0] == "M":
    if altura >= 1.70:
        print("Apto!")
elif sexo[0] == "F":
    if altura >= 1.60:
        print("Apta!")
else:
    print("Inapto(a)!")
