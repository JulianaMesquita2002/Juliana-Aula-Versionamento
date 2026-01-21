def d_conta():
    
    while True:
        try:
            valor_total = float(input("Valor total da conta: R$ "))
            pessoas = int(input("Número de pessoas para dividir: "))

            if pessoas <= 0:
                raise ZeroDivisionError

            divisao = valor_total / pessoas

        except ValueError:
            print("Digite um número válido")

        except ZeroDivisionError:
            print("O número de pessoas deve ser pelo menos 1")

        else:
            print(f"Cada pessoa pagará R$ {divisao:.2f}")


        finally:
            print("Programa finalizado")