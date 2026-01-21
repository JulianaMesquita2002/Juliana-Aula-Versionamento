from segurança import*

usuario = input ("DIGITE SEU USUÁRIO:")
senha = input ("DIGITE SUA SENHA:")

esta_liberado = verificar_credenciais(usuario, senha)

if esta_liberado:
    print ("ACESSO LIBERADO!")

else:
    print ("BLOQUEADO!")