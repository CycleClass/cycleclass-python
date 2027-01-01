# Missão 48 — Cifra de César
alfabeto = "abcdefghijklmnopqrstuvwxyz"

opcao = input("1 codificar, 2 decodificar: ")
mensagem = input("Mensagem: ").lower()
chave = int(input("Chave (1 a 25): "))
if opcao == "2":
    chave = -chave

trocado = alfabeto[chave:] + alfabeto[:chave]
cifra = {}
for i in range(26):
    cifra[alfabeto[i]] = trocado[i]

letras = []
for letra in mensagem:
    letras.append(cifra.get(letra, letra))
print("".join(letras))
