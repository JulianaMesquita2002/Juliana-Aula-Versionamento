senha_correta= "1234"
senha_digitada= input ("Digite a senha: \n")

while senha_digitada != senha_correta:
    print ("Senha Incorreta! Tente novamente")
    senha_digitada = input ("Digite a senha: \n")
    print ("Acesso permitido! Bem vindo ao Sistema")