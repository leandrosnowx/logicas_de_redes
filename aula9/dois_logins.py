usuario = input("Usuário: ")
senha = input("Senha: ")

if (usuario == "atila" and senha == "12345") or \
   (usuario == "olivi" and senha == "54321"):
    print("Seja bem vindo!")
else:
    print("Usuário e senha não conferem")