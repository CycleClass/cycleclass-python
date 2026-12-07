# Missão 28 - Tabuada em grade
# Mostrar as tabuadas de 1 a 9 numa grade só, com 9 linhas e 9 colunas alinhadas.

for linha in range(1, 10):
    for coluna in range(1, 10):
        print(f"{linha * coluna:3}", end="")
    print()
