# Missão 46 — Frase espelho
acentos = {
    "á": "a", "à": "a", "â": "a", "ã": "a",
    "é": "e", "ê": "e", "í": "i", "ó": "o",
    "ô": "o", "õ": "o", "ú": "u", "ç": "c",
}

frase = input("Digite uma frase: ").lower()
letras = []
for letra in frase:
    if letra.isalpha():
        letras.append(acentos.get(letra, letra))

limpa = "".join(letras)
if limpa == limpa[::-1]:
    print("É um palíndromo!")
else:
    print("Não é um palíndromo.")
