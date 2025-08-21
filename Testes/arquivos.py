import os
os.system("cls" if os.name == "nt" else "clear")

arquivo = open("dados.txt", "w", encoding="utf-8")
arquivo.write("Primeira linha\n")
arquivo.close()
print("Arquivo gravado com sucesso!")

arquivo = open("dados.txt", "r",encoding="utf-8")
conteudo = arquivo.read()
print("Conteudo do arquivo: \n")
print(conteudo)

arquivo = open("dados.txt", "a", encoding="utf-8")
arquivo.write("Olha só minha nova linha\n")
arquivo.close()
print("Arquivo gravado com sucesso!")

arquivo = open("dados.txt", "a", encoding="utf-8")
msg = input("Digite o conteudo do arquivo: \n")
arquivo.write(msg + "\n")
arquivo.close()
print("Arquivo gravado com sucesso!")

