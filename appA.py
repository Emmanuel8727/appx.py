usuarios = []
login_sucesso = False


def cadastrar():
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")

    usuarios.append({
        "usuario": usuario,
        "senha": senha
    })

    print("Usuário cadastrado com sucesso!")


def login():
    global login_sucesso
    login_sucesso = False

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    for u in usuarios:
        if u["usuario"] == usuario and u["senha"] == senha:
            print("acesso liberado!")
            login_sucesso = True
            return

    print("acesso liberado!" if login_sucesso else "Usuário ou senha incorretos.")


def trocar_senha():
    usuario = input("Digite seu usuário: ")
    senha_atual = input("Digite a senha atual: ")

    for u in usuarios:
        if u["usuario"] == usuario and u["senha"] == senha_atual:
            nova_senha = input("Digite a nova senha: ")
            u["senha"] = nova_senha
            print("Senha alterada com sucesso!")
            return

    print("Usuário ou senha incorretos.")


def sair():
    global login_sucesso
    login_sucesso = False
    print("Saindo...")



def sistema():
    while True:

        if login_sucesso:
            print("\n1. Logout | 2. Trocar senha | 3. Sair")
            opcao = input("Escolha: ")

            match opcao:
                case "1":
                    sair()

                case "2":
                    trocar_senha()

                case "3":
                    print("Encerrando sistema...")
                    break

                case _:
                    print("Opção inválida.")

        else:
            print("\n1. Cadastrar | 2. Login | 3. Trocar senha | 4. Sair")
            opcao = input("Escolha: ")

            match opcao:

                case "1":
                    cadastrar()

                case "2":
                    login()

                case "3":
                    trocar_senha()

                case "4":
                    print("Encerrando sistema...")
                    break

                case _:
                    print("Opção inválida.")


sistema()