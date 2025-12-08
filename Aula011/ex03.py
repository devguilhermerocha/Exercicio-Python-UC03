def horasf(hour):
    if hour > 12:
        hour - 12
    return hour

def horario(hour):
    if hour < 12:
        return "A.M"
    else:
        return "P.M"

print("Convertendo o padrão 24 horas para 12 horas")
hora = 24
minu = 60
while minu > 59:
    minu = int(input("Quantos Minutos: "))
while hora > 23:
    hora = int(input("Qual é Horas: "))

print("{}:{} {}".format(horasf(hora), minu, horario(hora)))
