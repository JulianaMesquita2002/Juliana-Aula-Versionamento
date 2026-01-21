def soma_numeros(valor1,valor2):
    soma= valor1 + valor2

    return soma
valor_um = int (input("Digite o valor 1 \n"))

valor_dois= int(input("Digite o valor 2\n"))

soma = soma_numeros (valor_um, valor_dois)
print (f' O valor da soma é { soma }!\n')