# Missão 34 - Lista do mercado
# Pedir itens até digitar fim e mostrar a lista numerada.

mercado = []
while True:
    item = input("Item (ou fim): ")
    if item == "fim":
        break
    mercado.append(item)

print("Lista do mercado:")
for i in range(len(mercado)):
    print(i + 1, "-", mercado[i])
