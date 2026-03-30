# Entrada do salário
salario = float(input("Digite o salário (R$): "))

# Cálculo do INSS (2023 - simplificado por faixa)
if salario <= 1320:
    inss = salario * 0.075
elif salario <= 2571.29:
    inss = salario * 0.09
elif salario <= 3856.94:
    inss = salario * 0.12
else:
    inss = salario * 0.14

# Base para IRRF
base_irrf = salario - inss

# Cálculo do IRRF (2023)
if base_irrf <= 1903.98:
    irrf = 0
elif base_irrf <= 2826.65:
    irrf = base_irrf * 0.075 - 142.80
elif base_irrf <= 3751.05:
    irrf = base_irrf * 0.15 - 354.80
elif base_irrf <= 4664.68:
    irrf = base_irrf * 0.225 - 636.13
else:
    irrf = base_irrf * 0.275 - 869.36

# Garantir que não fique negativo
if irrf < 0:
    irrf = 0

# Resultado
print(f"Salário bruto: R$ {salario:.2f}")
print(f"Desconto INSS: R$ {inss:.2f}")
print(f"Desconto IRRF: R$ {irrf:.2f}")
print(f"Salário líquido: R$ {salario - inss - irrf:.2f}")