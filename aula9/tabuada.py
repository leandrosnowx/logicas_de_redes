# Programa para mostrar a tabuada de um número

numero = int(input("Digite o número que deseja ver a tabuada: "))

print("******************************")

contador = 1
while contador <= 10:
    resultado = numero * contador
    print(f"{contador} x {numero} = {resultado}")
    contador += 1