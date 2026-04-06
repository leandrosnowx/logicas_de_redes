valor = input("Digite um número inteiro: ")

if valor == "" or valor.isspace():
    print("Dado inválido")
else:
    numero = int(valor)
    print(numero)