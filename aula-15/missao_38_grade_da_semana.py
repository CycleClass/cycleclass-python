# Missão 38 - Grade da semana
# Lista dentro de lista: 7 dias x 3 turnos.

dias = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
turnos = ["Manhã", "Tarde", "Noite"]
grade = []
for dia in dias:
    linha = []
    for turno in turnos:
        linha.append(input(dia + " " + turno + ": "))
    grade.append(linha)

for i in range(len(dias)):
    print(dias[i], grade[i])
