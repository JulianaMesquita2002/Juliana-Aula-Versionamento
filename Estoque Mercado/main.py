from processamento import cadastrar_item, gerar_relatorio, somar_estoque
from visual import limpar_tela, exibir_menu, separador

estoque = [
    ["Arroz", 20.0, 5],
    ["Feijão", 10.0, 2],
    ["Macarrão", 6.5, 8],
    ["Açúcar", 4.0, 10],
    ["Café", 15.0, 3],
    ["Óleo", 7.5, 6]
]

while True:
    limpar_tela()
    print("=== ESTOQUE MERCADO ===")
    separador()
    exibir_menu()
    separador()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do produto: ")
        preco = float(input("Preço: "))
        qtd = int(input("Quantidade: "))
        cadastrar_item(estoque, nome, preco, qtd)
        print("Produto cadastrado com sucesso!")
        input("Pressione ENTER para continuar")

    elif opcao == "2":
        separador()
        gerar_relatorio(estoque)
        separador()
        input("Pressione ENTER para continuar")

    elif opcao == "3":
        total = somar_estoque(estoque)
        separador()
        print(f"Valor total do estoque: R${total:.2f}")
        separador()
        input("Pressione ENTER para continuar")

    elif opcao == "0":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida!")
        input("Pressione ENTER para continuar")