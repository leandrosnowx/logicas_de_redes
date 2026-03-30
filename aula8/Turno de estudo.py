turno = input("Digite o turno (M-Matutino / V-Vespertino / N-Noturno): ")

if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa Noite!")
else:
    print("Valor Inválido!")