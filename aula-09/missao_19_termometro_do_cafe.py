# Missão 19 - Termômetro do café
# Ler a temperatura do café e classificar em gelado, morno, perfeito
# ou "vulcão".

temperatura = float(input("Temperatura do café (°C)? "))

if temperatura < 40:
    print("Gelado. Melhor esquentar.")
elif temperatura < 60:
    print("Morno. Já foi melhor.")
elif temperatura <= 70:
    print("Perfeito! Pode tomar.")
else:
    print("Vulcão! Espere esfriar um pouco.")
