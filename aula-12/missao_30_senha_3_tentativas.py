# Missão 30 - Senha com 3 tentativas
# Pedir a senha até 3 vezes. Parar ao acertar e avisar quando as tentativas acabarem.

SENHA = "python"
acertou = False

for tentativa in range(1, 4):
    digitada = input(f"Tentativa {tentativa} de 3 - senha: ")
    if digitada == SENHA:
        acertou = True
        break
    print("Senha errada.")

if acertou:
    print("Acesso liberado!")
else:
    print("Acesso bloqueado. As 3 tentativas acabaram.")
