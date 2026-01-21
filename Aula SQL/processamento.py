from database import iniciar_banco_de_dados, adicionar_tarefa, listar_tarefas,excluir_tarefa_pelo_id

iniciar_banco_de_dados()

def criar_tarefa(tarefa):
    tarefa_criada= adicionar_tarefa(tarefa)

    if tarefa:
        print("TAREFA CRIADA COM SUCESSO!")
    else:
        print(" OCORREU UM ERRO AO CRIAR A TAREFA. TENTE NOVAMENTE!")    

def listar_tarefas():
    tarefas = listar_tarefas()

    for tarefa in tarefas:
        
        print ("===============TAREFAS ===============\n")
        print ("ID            |      NOME DA TAREFA    ")  
        

        for tarefa in tarefas:
            print(f"{tarefa.id}        |       {tarefa.nome}")

            print (f" TOTAL DE TAREFA: {len (tarefas)}")

def excluir_tarefa (id):
    tarefa_excluida = excluir_tarefa_pelo_id(id)

    if tarefa_excluida:
        print ("TAREFA REMOVIDA COM SUCESSO!")
    else: 
        print("OCORREU UM ERRO AO REMOVER A TAREFA. TENTE NOVAMENTE!")
                      
