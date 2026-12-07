# Missão 29 - Calendário sem domingos
# Listar os dias de 1 a 30, sabendo que o dia 1 é segunda-feira, pulando os domingos.

for dia in range(1, 31):
    if dia % 7 == 0:
        continue
    print(f"Dia {dia}")
