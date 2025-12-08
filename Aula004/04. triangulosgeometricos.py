l = list()
for i in range(3):
    lado = float(input(f"Digite o {i+1}° valor do triângulo: "))
    l.append(lado)
# a+b>c, a+c>b, b+c>a
if l[0] + l[1] > l[2] and l[0] + l[2] > l[1] and l[1] + l[2] > l[0]:
    print("É possível fazer um triângulo!")
    if l[0] == l[1] == l[2]:
        print("O triângulo se identificar como: Equilátero")
    elif l[0] == l[1] or l[0] == l[2] or l[1] == l[2]:
        print("O triângulo se identificar como: Isósceles")
    else:
        print("O triângulo se identificar como: Escaleno")
else:
    print("Não é possível fazer um triângulo!")
