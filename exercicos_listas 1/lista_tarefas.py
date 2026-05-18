
lista_tarefas = []

print("--- Cadastro de Tarefas ---")
print("(Digite 'fim' para encerrar e exibir a lista)\n")

while True:
    tarefa = input("Digite uma tarefa: ").strip()
    

    if tarefa.lower() == "fim":
        break
        

    if tarefa:
        lista_tarefas.append(tarefa)
    else:
        print("Por favor, digite uma tarefa válida.")

print("\n" + "="*30)
print("       SUA LISTA DE TAREFAS     ")
print("="*30)

if len(lista_tarefas) == 0:
    print("Nenhuma tarefa foi cadastrada.")
else:
    for i, tarefa in enumerate(lista_tarefas, start=1):
        print(f"{i}. {tarefa}")