# Missão 43 — Agenda de bolso
agenda = {}

while True:
    opcao = input("1 cadastrar, 2 buscar, 3 apagar (ou fim): ")
    if opcao == "fim":
        break
    nome = input("Nome: ")
    if opcao == "1":
        agenda[nome] = input("Telefone: ")
        print("Contato salvo.")
    elif opcao == "2":
        print(agenda.get(nome, "Contato não encontrado."))
    elif opcao == "3":
        if nome in agenda:
            del agenda[nome]
            print("Contato apagado.")
        else:
            print("Contato não encontrado.")
    else:
        print("Opção inválida.")
