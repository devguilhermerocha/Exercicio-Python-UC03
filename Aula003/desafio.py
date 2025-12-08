megabytes = int(input("Qual é o tamanho do arquivo em MB: "))
velocidade = int(input("Qual é a velocidade de internet em Mbps: "))
tempo_estimado = (velocidade / 8) * 60
tempo_total = megabytes / tempo_estimado
tempo_total = tempo_total 
print(f"Com arquivo que pesa {megabytes}MB, e a velocidade da internet e {velocidade}Mbps.\nO tempo estimado é de {tempo_total:.2f} Minutos")
