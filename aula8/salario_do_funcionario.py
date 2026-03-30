# Entrada do salário
salario = float(input("Digite o salário atual (R$): "))

# Verificação da faixa e cálculo do reajuste
if salario <= 1000:
    percentual = 0.20
elif salario <= 1700:
    percentual = 0.15
elif salario <= 2300:
    percentual = 0.10
else:
    percentual = 0.05

# Cálculo do aumento
aumento = salario * percentual
novo_salario = salario + aumento

# Saída dos resultados
print(f"Salário antigo: R$ {salario:.2f}")
print(f"Percentual de aumento: {percentual * 100:.0f}%")
print(f"Valor do aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")