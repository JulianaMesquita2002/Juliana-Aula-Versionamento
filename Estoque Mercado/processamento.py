def cadastrar_item(lista, nome, preco, qtd):
    item = [nome, preco, qtd]
    lista.append(item)

def gerar_relatorio(lista):
    for item in lista:
        nome = item[0]
        preco = item[1]
        qtd = item[2]
        print(f"Produto: {nome} | Preço: R${preco:.2f} | Quantidade: {qtd}")


def somar_estoque(lista):
    total = 0
    for item in lista:
        total += item[1] * item[2]
    return total
