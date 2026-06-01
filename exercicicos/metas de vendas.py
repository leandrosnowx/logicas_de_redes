venda = [250, 330, 440, 540, 350, 250, 368, 40, 250, 30, 30]
vendedores = ['maria', 'mara', 'joão', 'silva', 'santos', 'mario', 'carlos', 'marly', 'xuxa', 'chica', 'zinha']

meta = 50
indice = 0

while indice < len(vendedores):
    if venda[indice] >= meta:
        print(vendedores[indice])
    indice += 1
