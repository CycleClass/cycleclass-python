# Missão 21 (desafio) - Bhaskara completo
# Completar a missão 12: tratar delta negativo, zero e positivo.

a = float(input("a? "))
b = float(input("b? "))
c = float(input("c? "))

delta = b ** 2 - 4 * a * c
print(f"Delta: {delta}")

if delta < 0:
    print("Delta negativo: não existem raízes reais.")
elif delta == 0:
    x = -b / (2 * a)
    print(f"Delta zero: uma raiz só, x = {x}")
else:
    x1 = (-b + delta ** 0.5) / (2 * a)
    x2 = (-b - delta ** 0.5) / (2 * a)
    print(f"x1 = {x1}")
    print(f"x2 = {x2}")
