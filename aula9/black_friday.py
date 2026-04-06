preco = float(input("Digite o valor da compra: "))

print("Forma de pagamento:")
print("1 - À vista (10%)")
print("2 - Débito (5%)")
print("3 - Crédito (3%)")
print("4 - PIX (7.5%)")

opcao = input("Escolha a opção: ")

if opcao == "1":
    desconto = 0.10
elif opcao == "2":
    desconto = 0.05
elif opcao == "3":
    desconto = 0.03
elif opcao == "4":
    desconto = 0.075
else:
    print("Opção inválida!")
    desconto = 0

valor_final = preco * (1 - desconto)
print(f"Valor final: R$ {valor_final:.2f}")