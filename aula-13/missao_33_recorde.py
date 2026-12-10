# Missão 33 - Recorde
# Perguntar "jogar de novo?" e guardar o recorde de menos tentativas da sessão.

import random

recorde = 0

while True:
    secreto = random.randint(1, 100)
    tentativas = 0
    palpite = 0

    while palpite != secreto:
        palpite = int(input("Seu palpite (1 a 100): "))
        tentativas += 1
        if palpite > secreto:
            print("Tente menor.")
        elif palpite < secreto:
            print("Tente maior.")

    print(f"Acertou em {tentativas} tentativas!")

    if recorde == 0 or tentativas < recorde:
        recorde = tentativas
        print(f"Novo recorde: {recorde} tentativas!")
    else:
        print(f"O recorde é {recorde} tentativas.")

    de_novo = input("Jogar de novo? (s/n): ")
    if de_novo != "s":
        break

print("Até a próxima!")
