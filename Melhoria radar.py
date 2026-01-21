sair: bool = False

while not sair:
    velocidade = int(input("Digite a velocidade do automovel (0 para sair):\n"))

    if velocidade == 0:
        sair = True

    print ("Sitema encerrado!")             
else:

    if velocidade > 80:
        excesso = velocidade - 80
        multa = excesso * 5

        print("Você foi multado! Valor a pagar R$",multa)
    else:
        print("Dentro do limite. Boa viagem!")