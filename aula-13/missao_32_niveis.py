# Missão 32 - Níveis
# Escolher a dificuldade: fácil (1 a 10), médio (1 a 100) ou difícil (1 a 1000).

import random

print("Escolha o nível: 1 fácil · 2 médio · 3 difícil")
nivel = int(input("Nível: "))

if nivel == 1:
    maximo = 10
elif nivel == 2:
    maximo = 100
else:
    maximo = 1000

secreto = random.randint(1, maximo)
tentativas = 0
palpite = 0

while palpite != secreto:
    palpite = int(input(f"Seu palpite (1 a {maximo}): "))
    tentativas += 1
    if palpite > secreto:
        print("Tente menor.")
    elif palpite < secreto:
        print("Tente maior.")

print(f"Acertou em {tentativas} tentativas!")
