
lista_compras = []


opcao = "0"
while opcao != "6":

    print("\n--- LISTA DE COMPRAS ---")
    print("1 - Adicionar à lista")
    print("2 - Pesquisar item")
    print("3 - Remover item")
    print("4 - Alterar item")
    print("5 - Listar produtos")
    print("6 - Sair")
    
    opcao = input("Escolha uma opção: ")
    

    if opcao == "1":
        item = input("Nome do produto para adicionar: ")
        lista_compras.append(item)
        print("Item adicionado!")
        

    elif opcao == "2":
        item = input("Nome do produto para buscar: ")
        if item in lista_compras:
            print("Sim, este produto está na lista!")
        else:
            print("Não, este produto NÃO está na lista.")
            

    elif opcao == "3":
        item = input("Nome do produto para remover: ")
        if item in lista_compras:
            lista_compras.remove(item)
            print("Item removido!")
        else:
            print("Esse produto não foi encontrado na lista.")
            

    elif opcao == "4":
        item_antigo = input("Qual item você quer mudar? ")
        if item_antigo in lista_compras:
        
            item_novo = input("Qual é o novo nome? ")
            
        
            posicao = lista_compras.index(item_antigo)
            
            lista_compras[posicao] = item_novo
            print("Item alterado com sucesso!")
        else:
            print("Esse produto não está na lista.")
            

    elif opcao == "5":
        print("\nSua lista atual:")
        if len(lista_compras) == 0:
            print("A lista está vazia.")
        else:
        
            for item in lista_compras:
                print("-", item)
                

    elif opcao == "6":
        print("Programa encerrado. Até logo!")
        

    else:
        print("Opção inválida! Digite um número de 1 a 6.")