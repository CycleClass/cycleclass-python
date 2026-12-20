# Missão 40 — Roteiro de viagem
# Distâncias aproximadas, em km, desde a parada anterior
paradas = [
    ("Curitiba", 0),
    ("Ponta Grossa", 115),
    ("Guarapuava", 165),
    ("Cascavel", 250),
]

total = 0
for cidade, km in paradas:
    print(f"{cidade}: {km} km")
    total += km

print(f"Total da viagem: {total} km")
