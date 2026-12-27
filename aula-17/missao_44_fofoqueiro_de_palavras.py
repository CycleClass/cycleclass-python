# Missão 44 — Fofoqueiro de palavras
contagem = {}

while True:
    palavra = input("Palavra do texto (ou fim): ").lower()
    if palavra == "fim":
        break
    contagem[palavra] = contagem.get(palavra, 0) + 1

for palavra, qtd in contagem.items():
    print(palavra, "-", qtd)
