# Missão 27 - Soma até N
# Ler um número N e mostrar a soma de 1 até N.

n = int(input("Somar de 1 até: "))

soma = 0
for numero in range(1, n + 1):
    soma = soma + numero

print(f"A soma de 1 até {n} é {soma}")
