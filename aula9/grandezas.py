
opcao = input("Qual grandeza deseja calcular? ")

if opcao == "1":
    R = float(input("Informe a Resistência (Ohm): "))
    I = float(input("Informe a Corrente (A): "))
    U = R * I
    print(f"Tensão = {U:.2f} V")

elif opcao == "2":
    U = float(input("Informe a Tensão (V): "))
    I = float(input("Informe a Corrente (A): "))
    if I != 0:
        R = U / I
        print(f"Resistência = {R:.2f} Ohm")
    else:
        print("Erro: divisão por zero")

elif opcao == "3":
    U = float(input("Informe a Tensão (V): "))
    R = float(input("Informe a Resistência (Ohm): "))
    if R != 0:
        I = U / R
        print(f"Corrente = {I:.2f} A")
    else:
        print("Erro: divisão por zero")

elif opcao == "4":
    print("Programa encerrado")

else:
    print("Opção inválida!")