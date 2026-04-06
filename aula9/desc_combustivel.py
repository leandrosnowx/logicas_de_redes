litros = float(input("Quantidade de litros: "))
tipo = input("Tipo (A-Álcool / G-Gasolina): ")

if tipo == "A" or tipo == "a":
    preco = 2.89
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05

elif tipo == "G" or tipo == "g":
    preco = 4.95
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06

else:
    print("Tipo inválido")
    preco = 0
    desconto = 0

valor = litros * preco * (1 - desconto)
print(f"Valor a pagar: R$ {valor:.2f}")