#Antes de começar devemos declara dois vetores, sendo eles o (texto) e o (palindromo).
texto = []
palindromo = []
frase = input("Informe a frase: ").strip() #Iremos pedir ao usuário alguma frase.

for letra in frase.upper(): # Com a frase será pecorrido index(letra) por index(letra) da frase em maiusculo.

    if letra != " ": #Colocaremos uma condiçõo para verificar o texto se tiver algum espaço, o espaço será removido.

        #Com espaços removidos, também tem que remover as pontuações.
        if letra != "." or letra != "," or letra != "?" or letra != ";" or letra != "-" or letra != '"':
            texto.append(letra) #Para facilitar a verificação, vamos adicionar o index(letra) no vetor texto.
            palindromo.insert(0, letra) #Deve ser adicionado o index(letras) na possição 0, para que o vetor palindromo esteja invertido ao comprara com a frase.

if texto == palindromo: #Essa condição verificar se a frase é um palindromo.
    print(f"A FRASE: {frase} É um palindromo!")
else:
    print(f"A FRASE: {frase} NÃO É um palindromo!")