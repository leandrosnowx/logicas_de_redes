import math

# Entrada dos números
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Menu de opções
print("\nEscolha a operação:")
print("1 - Adição")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
print("5 - Potência")
print("6 - Raiz quadrada (do primeiro número)")
print("7 - Verificar se o primeiro número é par")
print("8 - Verificar se o primeiro número é ímpar")

opcao = int(input("Digite a opção: "))

# Operações
if opcao == 1:
    print("Resultado:", num1 + num2)

elif opcao == 2:
    print("Resultado:", num1 - num2)

elif opcao == 3:
    print("Resultado:", num1 * num2)

elif opcao == 4:
    if num2 != 0:
        print("Resultado:", num1 / num2)
    else:
        print("Erro: divisão por zero!")

elif opcao == 5:
    print("Resultado:", num1 ** num2)

elif opcao == 6:
    if num1 >= 0:
        print("Resultado:", math.sqrt(num1))
    else:
        print("Erro: não existe raiz quadrada de número negativo nos reais.")

elif opcao == 7:
    if num1 % 2 == 0:
        print("O número é par.")
    else:
        print("O número não é par.")

elif opcao == 8:
    if num1 % 2 != 0:
        print("O número é ímpar.")
    else:
        print("O número não é ímpar.")

else:
    print("Opção inválida!")