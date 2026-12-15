# Missão 36 - Lista do churrasco
# Cadastrar convidados sem repetir nome (usa in).

convidados = []
while True:
    nome = input("Nome (ou fim): ")
    if nome == "fim":
        break
    if nome in convidados:
        print(nome, "já está na lista!")
    else:
        convidados.append(nome)

print("Convidados:", len(convidados))
for nome in convidados:
    print("-", nome)
