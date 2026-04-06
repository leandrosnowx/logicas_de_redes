# Entrada
distancia = float(input("Digite a distância da viagem em km: "))

# Cálculo do preço
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45

# Saída
print(f"Preço da passagem: R$ {preco:.2f}")