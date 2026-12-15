# Missão 35 - Boletim da turma
# Maior, menor, média e quantas notas ficaram acima da média.

quantidade = int(input("Quantas notas? "))
notas = []
for i in range(quantidade):
    nota = float(input("Nota: "))
    notas.append(nota)

media = sum(notas) / len(notas)
acima = 0
for nota in notas:
    if nota > media:
        acima += 1

print("Maior:", max(notas))
print("Menor:", min(notas))
print("Média:", media)
print("Acima da média:", acima)
