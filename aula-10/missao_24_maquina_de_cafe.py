# Missão 24 - Máquina de café
# Menu: 1 expresso (R$ 5,00), 2 cappuccino (R$ 7,50), 0 sair.
# Somar a conta até o cliente sair.

conta = 0.0

print("=== MÁQUINA DE CAFÉ ===")
print("1 - Expresso     R$ 5,00")
print("2 - Cappuccino   R$ 7,50")
print("0 - Sair")

opcao = int(input("Opção: "))

while opcao != 0:
    if opcao == 1:
        conta = conta + 5.00
        print("Expresso adicionado.")
    elif opcao == 2:
        conta = conta + 7.50
        print("Cappuccino adicionado.")
    else:
        print("Opção inválida.")
    opcao = int(input("Opção: "))

print(f"Total a pagar: R$ {conta:.2f}")
