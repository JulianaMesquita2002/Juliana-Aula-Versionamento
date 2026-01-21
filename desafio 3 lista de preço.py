def analisar_preco(lista_preco):
    nova = []
    for i in lista_preco:
        if i > 100:
            nova.append(i)
    return nova


preco = [15.60, 150.00, 30.00, 190.00, 320.00, 570.00, 39.00, 250.00, 15.20]

resultado = analisar_preco(preco)
print(f"O resultado da análise é {resultado}")
    