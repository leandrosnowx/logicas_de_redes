# Menu
print("=== MENU ===")
print("1 - Calcular Tensão (U)")
print("2 - Calcular Resistência (R)")
print("3 - Calcular Corrente (I)")
print("4 - Sair")

opcao = input("Escolha uma opção: ")

if opcao == "1":
    R = float(input("Digite a Resistência (ohms): "))
    I = float(input("Digite a Corrente (ampères): "))
    U = R * I
    print(f"Tensão (U) = {U:.2f} V")

elif opcao == "2":
    U = float(input("Digite a Tensão (volts): "))
    I = float(input("Digite a Corrente (ampères): "))
    if I != 0:
        R = U / I
        print(f"Resistência (R) = {R:.2f} ohms")
    else:
        print("Erro: Corrente não pode ser zero.")

elif opcao == "3":
    U = float(input("Digite a Tensão (volts): "))
    R = float(input("Digite a Resistência (ohms): "))
    if R != 0:
        I = U / R
        print(f"Corrente (I) = {I:.2f} A")
    else:
        print("Erro: Resistência não pode ser zero.")

elif opcao == "4":
    print("Programa encerrado.")

else:
    print("Opção inválida!")