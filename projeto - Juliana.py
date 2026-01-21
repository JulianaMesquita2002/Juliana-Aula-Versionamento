tarefas = [
    "Lavar louça",
    "Varrer a casa",
    "Lavar o banheiro",
    "Levar o lixo"
]

pessoas = ["Juliana", "Will", "Ana"]

atividades = {
    "Juliana": 0,
    "Will": 0,
    "Ana": 0
}

while True:
    print("\n===== MENU TAREFAS DOMÉSTICAS =====")
    print("1 - Visualizar tarefas")
    print("2 - Escolher uma tarefa")
    print("3 - Ver total de atividades da semana")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\nLista de tarefas:")
        for tarefa in tarefas:
            print("-", tarefa)

    elif opcao == "2":
        print("\nEscolha uma tarefa:")
        for i, tarefa in enumerate(tarefas):
            print(f"{i + 1} - {tarefa}")

        escolha_tarefa = input("Digite o número da tarefa: ")

        if escolha_tarefa.isdigit():
            escolha_tarefa = int(escolha_tarefa)

            if 1 <= escolha_tarefa <= len(tarefas):
                print("Tarefa escolhida:", tarefas[escolha_tarefa - 1])

                print("\nQuem vai realizar a tarefa?")
                for i, pessoa in enumerate(pessoas):
                    print(f"{i + 1} - {pessoa}")

                escolha_pessoa = input("Digite o número da pessoa: ")

                if escolha_pessoa.isdigit():
                    escolha_pessoa = int(escolha_pessoa)

                    if 1 <= escolha_pessoa <= len(pessoas):
                        nome = pessoas[escolha_pessoa - 1]
                        atividades[nome] += 1
                        print(f"======={nome} realizou a tarefa!==========")
                    else:
                        print("Pessoa inválida.")
                else:
                    print("Digite apenas números.")
            else:
                print("Número de tarefa inválido.")
        else:
            print("Digite apenas números.")

    elif opcao == "3":
        print("\nTotal de atividade (segunda a sexta):")
        for pessoa, total in atividades.items():
            print(f"{pessoa}: {total} atividade")

    elif opcao == "4":
        print("Até logo!")
        break

    else:
        print("Opção inválida. Tente novamente.")