# Missão 23 - Cofrinho
# Somar depósitos até digitar 0. Mostrar o total, quantos depósitos
# foram feitos e o maior deles.

total = 0.0
quantidade = 0
maior = 0.0

deposito = float(input("Depósito (0 para encerrar): R$ "))

while deposito != 0:
    total = total + deposito
    quantidade = quantidade + 1
    if deposito > maior:
        maior = deposito
    deposito = float(input("Depósito (0 para encerrar): R$ "))

print(f"Total no cofrinho: R$ {total:.2f}")
print(f"Depósitos: {quantidade}")
print(f"Maior depósito: R$ {maior:.2f}")
