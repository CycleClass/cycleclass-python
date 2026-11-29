# Missão 20 (desafio) - Aniversário de 29/02
# Ler um ano e dizer se quem nasceu em 29 de fevereiro faz aniversário
# "de verdade" nele, ou seja, se o ano é bissexto.
# Regra: divisível por 4 e não por 100, ou então divisível por 400.

ano = int(input("Ano? "))

if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
    print(f"{ano} é bissexto: tem 29/02. Parabéns de verdade!")
else:
    print(f"{ano} não é bissexto: o bolo fica para 28/02 ou 01/03.")
