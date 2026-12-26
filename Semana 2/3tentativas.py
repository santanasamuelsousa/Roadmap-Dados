#Senha com 3 tentativas: se errar as 3, bloqueie



senhaoficial = int(input("Cadastre sua senha oficial: "))
tentativas = 0

while True:
    senha = int(input("Digite sua senha"))
    if senha == senhaoficial:
        print("Logado com sucesso")
        print("Seja bem vindo!")
        break
    else:
        ("Erro tente novamente")
        tentativas = tentativas + 1
        if tentativas == 3:
            print("Acesso bloqueado")
            break