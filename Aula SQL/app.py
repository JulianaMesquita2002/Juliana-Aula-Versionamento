from visual import *
from processamento import *

def iniciar_gerenciador_de_tarefas():

    exibir_nome_sistema()

    while True:
        mostrar_menu()

        opcao = exibir_input ("DIGITE UMA OPÇÃO: ")

        if opcao == "1": 
            nome = exibir_input ("DIGITE O NOME DA TAREFA:")
            adicionar_tarefa (nome)
            separador ()
        elif opcao == "2 ":
            listar_tarefas()
            separador ()
        elif opcao == "3":
            listar_tarefas()
            id = exibir_input ("DIGITE O ID DA TAREFA QUE DESEJA REMOVER:")

            excluir_tarefa(id)
            separador ()
        elif opcao == "0":
            print("ENCERRANDO SISTEMA...")
            separador ()
            break
        else:
            print(" OPÇÃO INVÁLIDA!")   




