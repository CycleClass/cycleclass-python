# Missão 45 — Comanda da lanchonete
cardapio = {"pastel": 8, "coxinha": 6.5, "suco": 7, "café": 4}
total = 0

while True:
    item = input("Item do pedido (ou fim): ")
    if item == "fim":
        break
    if item in cardapio:
        total += cardapio[item]
        print(item, "- R$", cardapio[item])
    else:
        print(item, "não está no cardápio.")

print("Total do pedido: R$", total)
