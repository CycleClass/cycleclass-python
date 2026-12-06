# Missão 26 - Tabuada caprichada
# Ler um número e mostrar a tabuada dele, de 1 a 10, bem formatada.

numero = int(input("Tabuada de qual número? "))

print(f"=== Tabuada do {numero} ===")
for i in range(1, 11):
    print(f"{numero} x {i:2} = {numero * i:3}")
