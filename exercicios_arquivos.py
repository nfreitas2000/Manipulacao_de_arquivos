import os
os.system("cls" if os.name == "nt" else "clear")

# Variáveis globais =====================================

caminho_dir = "C://Users//labsfiap//python//Exercicio//"
arquivo_base = "arquivoPrincipal.txt"

menu = {
    "1": "Nomear arquivo",
    "2": "Sobrescrever o arquivo",
    "3": "Editar o arquivo",
    "4": "Criar um novo arquivo",
    "5": "Exibir um novo arquivo",
    "0": "Sair",
}

# SUBALGORITMOS =====================================

def Menu(menu: dict) -> int:
    print("=" * 50)
    for k, v in menu.items():
        print(f'{k} - {v}')
    print("=" * 50)
    entrada = input("Digite: ")
    return entrada

def nomear_arquivo(dir: dict) -> None:
    if (len(dir) != 0):
        print("Não existem arquivos criados nesse diretório")
    else:
        print("Selecione o arquivo que você deseja renomear: ")
        for k, v in dir.items():
            print(f"{k} - {v}")

def criar_arquivo(DirPath: str) -> None:
    nome = input("Digite o nome do arquivo que você deseja criar: ")
    try:
        arquivo = open(DirPath + nome + ".txt", "x")
        arquivo.close()
        print("Arquivo criado com sucesso!")
    except FileExistsError:
        print("O arquivo já existe!")

def sobrescrever(file: str) -> None:
    conteudo = input("Digite o que você deseja sobrescrever no arquivo: ")
    arquivo = open(file, "w")
    arquivo.write(conteudo)
    arquivo.close()
    print("Arquivo sobrescrito com sucesso!")

    

# PROGRAMA PRINCIPAL =====================================

while (True):
    match (Menu(menu)):
        case "0":
            break
        case "1":
            nomear_arquivo()
        case "2":
            sobrescrever(arquivo_base)
        case "4":
            criar_arquivo(caminho_dir)
        case _:
            print("Entrada inválida!")
            input("Pressione para continuar . . .")