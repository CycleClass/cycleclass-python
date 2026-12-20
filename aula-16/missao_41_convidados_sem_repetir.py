# Missão 41 — Convidados sem repetir
convidados = set()

while True:
    nome = input("Nome do convidado (ou fim): ")
    if nome == "fim":
        break
    convidados.add(nome)

lista = list(convidados)
lista.sort()

print(f"{len(lista)} convidados:")
for nome in lista:
    print("-", nome)
