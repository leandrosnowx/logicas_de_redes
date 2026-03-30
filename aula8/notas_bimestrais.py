# Entrada das notas
n1 = float(input("Digite a 1ª nota: "))
n2 = float(input("Digite a 2ª nota: "))
n3 = float(input("Digite a 3ª nota: "))
n4 = float(input("Digite a 4ª nota: "))

# Cálculo da média
media = (n1 + n2 + n3 + n4) / 4

# Determinação do conceito
if 9.0 <= media <= 10.0:
    conceito = "A"
elif 7.5 <= media <= 8.9:
    conceito = "B"
elif 6.0 <= media <= 7.4:
    conceito = "C"
elif 4.0 <= media <= 5.9:
    conceito = "D"
else:
    conceito = "E"

# Determinação da situação
if conceito in ["A", "B", "C"]:
    situacao = "APROVADO"
else:
    situacao = "REPROVADO"

# Saída
print("\nNotas:", n1, n2, n3, n4)
print(f"Média final: {media:.2f}")
print("Conceito:", conceito)
print("Situação:", situacao)