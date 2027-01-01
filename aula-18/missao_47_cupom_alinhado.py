# Missão 47 — Cupom alinhado
produtos = [("Arroz", 28.9), ("Feijão", 8.5), ("Café", 17)]
total = 0

for nome, preco in produtos:
    print(f"{nome:<10}{preco:>10.2f}")
    total += preco

print("-" * 20)
print(f"Total{total:>15.2f}")
