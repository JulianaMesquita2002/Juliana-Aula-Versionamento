velocidade_maxima:int = 80
valor_multa: float = 5
Velocidade_automóvel = input ("Digite a velocidade do automóvel: \n")
Velocidade_automóvel = int (Velocidade_automóvel)


if Velocidade_automóvel > velocidade_maxima: 
    excesso = Velocidade_automóvel-velocidade_maxima
    valor_multa= excesso*valor_multa

print (f"Você foi multado! \n Valor a pagar: R$ {valor_multa*excesso}")

else   
print ("Dentro da velocidade. Boa viagem")