
celsius_list = []
fahrenheit_list = []

print("--- Controle de Temperaturas ---")
print("(Digite 'sair' para encerrar e ver as médias)\n")


while True:
    entrada = input("Digite a temperatura em °C (ou 'sair'): ").strip()
    
    if entrada.lower() == "sair":
        break
        
    try:
    
        celsius = float(entrada)
        celsius_list.append(celsius)
    except ValueError:
        print("Entrada inválida! Digite um número válido ou 'sair'.")

if len(celsius_list) > 0:
    for c in celsius_list:
    
        f = (c * 1.8) + 32
        fahrenheit_list.append(f)
        

    media_c = sum(celsius_list) / len(celsius_list)
    media_f = sum(fahrenheit_list) / len(fahrenheit_list)
    

    print("\n" + "="*35)
    print("           RESULTADOS            ")
    print("="*35)
    print(f"Temperaturas em °C: {celsius_list}")
    print(f"Temperaturas em °F: {fahrenheit_list}")
    print("-" * 35)
    print(f"Média das temperaturas em Celsius:    {media_c:.2f}°C")
    print(f"Média das temperaturas em Fahrenheit: {media_f:.2f}°F")
else:
    print("\nNenhuma temperatura foi cadastrada.")