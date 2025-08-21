import os
os.system("cls" if os.name == "nt" else "clear")

nome_arquivo = "dados3.txt"

try:
    os.mkdir("d:\edson")
except FileExistsError:
    print("O arquivo já existe!")
else:
    arquivo = open(nome_arquivo, "x", encoding="utf-8")
    arquivo.write("Linha1\n")
    arquivo.write("Linha2\n")
    arquivo.write("Linha3\n")
    arquivo.write("Linha4\n")
    arquivo.close()
    print("Arquivo gravado com sucesso!")