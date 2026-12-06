# Missão 25 - Escala 12x36
# Quem trabalha na escala 12x36 faz plantão dia sim, dia não.
# Mostrar os dias de plantão de um mês de 30 dias, a partir do primeiro plantão.

primeiro = int(input("Dia do primeiro plantão (1 a 30): "))

print("Dias de plantão:")
for dia in range(primeiro, 31, 2):
    print("Dia", dia)
