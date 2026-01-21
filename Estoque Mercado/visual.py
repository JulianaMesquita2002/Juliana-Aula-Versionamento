import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def separador():
    print("-" * 30)

def exibir_menu():
    print("1 - Cadastrar produto")
    print("2 - Listar estoque")
    print("3 - Total do estoque")
    print("0 - Sair")