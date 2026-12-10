# Missão 31 - Só 7 chances
# Limitar o jogo a 7 tentativas e mostrar o número secreto se o jogador perder.

import random

secreto = random.randint(1, 100)
acertou = False

for tentativa in range(1, 8):
    palpite = int(input(f"Tentativa {tentativa} de 7: "))
    if palpite > secreto:
        print("Tente menor.")
    elif palpite < secreto:
        print("Tente maior.")
    else:
        acertou = True
        break

if acertou:
    print(f"Acertou em {tentativa} tentativas!")
else:
    print(f"Acabaram as chances. O número era {secreto}.")
