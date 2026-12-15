# Missão 39 - Peneira
# List comprehension: acima da média e múltiplos de 5.

valores = [12, 7, 25, 3, 40, 18, 10, 5]
media = sum(valores) / len(valores)
acima = [v for v in valores if v > media]
multiplos = [v for v in valores if v % 5 == 0]
print("Média:", media)
print("Acima da média:", acima)
print("Múltiplos de 5:", multiplos)
