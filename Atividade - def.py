print("============= SISTEMA DA BLACK FRIDAY =============")

valor_compra: float = float(input("DIGITE O VALOR DA COMPRA: \n"))
valor_desconto: float = 0
valor_final: float = 0
porcentagem_desconto: int = 0

def VALOR_INVÁLIDO():
    print("VALOR INVÁLIDO. TENTE UM VALOR POSITIVO!\n")
    
def ADICIONE_MAIS_PRODUTOS():
        print("Ops! Adicione mais produtos no seu carrinho para aproveitar os descontos.")


if valor_compra <= 0:
    VALOR_INVÁLIDO()
else:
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

    else:
        valor_final = valor_compra
        ADICIONE_MAIS_PRODUTOS()

    print("========== RESUMO DO PEDIDO ========== ")
    print(f"VALOR ORIGINAL: R${valor_compra:.2f}")
    print(f"PORCENTAGEM DO DESCONTO: {porcentagem_desconto}%")
    print(f"VALOR ECONOMIZADO: R${valor_desconto:.2f}")
    print(f"VALOR FINAL A PAGAR: R${valor_final:.2f}")