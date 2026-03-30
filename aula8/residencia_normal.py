consumo = float(input("Digite o consumo de água (m³): "))

if consumo <= 10:
    valor = 22.38
elif consumo <= 20:
    valor = consumo * 3.50
elif consumo <= 50:
    valor = consumo * 8.75
else:
    valor = consumo * 9.64

print(f"Valor da conta: R$ {valor:.2f}")