notas = []
media = 0

print("Notas do alunos:")
for pos in range(4):
    nota = float(input(f"{pos+1}° Bimestre: "))
    notas.append(notas)
    media += nota

media = media / len(notas)
print("A média das notas foi de", media) 
