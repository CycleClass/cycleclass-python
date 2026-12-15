# Missão 37 - Pódio da corrida
# Ordenar com sort e fatiar os 3 primeiros (lista de listas).

# versão só com lista de listas (sem zip), como na aula
corrida = []
for i in range(5):
    nome = input("Nome: ")
    tempo = float(input("Tempo: "))
    corrida.append([tempo, nome])

corrida.sort()
podio = corrida[:3]
medalhas = ["Ouro", "Prata", "Bronze"]
for i in range(len(podio)):
    print(medalhas[i], "-", podio[i][1], "-", podio[i][0])
