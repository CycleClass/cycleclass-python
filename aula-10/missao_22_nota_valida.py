# Missão 22 - Nota válida
# Pedir uma nota até que ela esteja entre 0 e 10.

nota = float(input("Digite a nota (0 a 10): "))

while nota < 0 or nota > 10:
    print("Nota inválida! Tente de novo.")
    nota = float(input("Digite a nota (0 a 10): "))

print(f"Nota registrada: {nota}")
