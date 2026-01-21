velocidade_maxima:int = 80
valor_multa: float = 5.00
velocidade_automóvel= int(input("Digite a velocidade do automóvel: \n"))



if velocidade_automóvel > velocidade_maxima: 
    excesso = velocidade_automóvel-velocidade_maxima
 
 
    print (f"Você foi multado! \n Valor a pagar: R$ {valor_multa*excesso}")

else:   
    print ("Dentro da velocidade. Boa viagem")