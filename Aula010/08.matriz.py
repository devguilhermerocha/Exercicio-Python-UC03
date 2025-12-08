from random import randint

bingo = []

while True:
    aleatorio = randint(1, 75)
    if len(bingo) == 0:
        bingo.append(aleatorio)
    else:
        acesso = 0
        for lin in range(len(bingo)):
            for col in range(len(bingo)):
                if bingo[col] != aleatorio:
                    acesso = 1

