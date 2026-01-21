valor_compra: float = float(input("DIGITE O VALOR DA COMPRA: \n"))
valor_desconto: float = 0
valor_final: float = 0

porcentagem_desconto: int = 0

if valor_compra >= 1000.00:
    porcentagem_desconto = 15
    valor_desconto = valor_compra * 0.15
    valor_final = valor_compra - valor_desconto

elif valor_compra >= 500.00:
    porcentagem_desconto = 5
    valor_desconto = valor_compra * 0.05
    valor_final = valor_compra - valor_desconto
elif valor_compra >= 100.00:
    porcentagem_desconto = 10
    valor_desconto = valor_compra * 0.1
    valor_final = valor_compra - valor_desconto


