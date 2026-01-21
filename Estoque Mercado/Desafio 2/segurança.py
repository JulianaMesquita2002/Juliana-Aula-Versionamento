def verificar_credenciais (usuario_digitado, senha_digitada):
    admin = {"user": "admin", "password": "1234"}

    return (usuario_digitado == admin.get ("user") and senha_digitada == admin.get ("password"))