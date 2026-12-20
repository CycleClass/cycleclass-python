# Missão 42 — Duas receitas
bolo = {"farinha", "ovo", "açúcar", "leite", "fermento"}
panqueca = {"farinha", "ovo", "leite", "sal"}

print("As duas usam:", bolo & panqueca)
print("Só o bolo usa:", bolo - panqueca)
print("Lista de compras:", bolo | panqueca)
