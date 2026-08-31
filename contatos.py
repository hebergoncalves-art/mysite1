# Gerenciador de Contatos

# Dicionário para armazenar os contatos
contatos = {}

# Loop principal do programa
while True:
    # Mostra o menu
    print("\n=== MENU PRINCIPAL ===")
    print("1. Adicionar contato")
    print("2. Visualizar contatos")
    print("3. Buscar contato")
    print("4. Deletar contato")
    print("5. Sair")
    
    # Pede a escolha do usuário
    opcao = input("\nEscolha uma opção (1-5): ")
    
    # Executa ação baseada na escolha
    if opcao == "1":
        nome = input("Digite o nome: ")
        telefone = input("Digite o telefone: ")

        contatos[nome] = telefone
        print("Contato adicionado com sucesso!")
    elif opcao == "2":
        if len(contatos) == 0:
            print("Nenhum contato cadastrado.")
        else:
            print("\n=== CONTATOS ===")
            for nome, telefone in contatos.items():
                print(f"Nome: {nome} | Telefone: {telefone}")
    elif opcao == "3":
        nome = input("Digite o nome que deseja buscar: ")

        if nome in contatos:
            print(f"Telefone de {nome}: {contatos[nome]}")
        else:
            print("Contato não encontrado.")
    elif opcao == "4":
        nome = input("Digite o nome que deseja deletar: ")

        if nome in contatos:
            del contatos[nome]
            print("Contato deletado com sucesso!")
        else:
            print("Contato não encontrado.")
    elif opcao == "5":
        print("Até logo!")
        break
    else:
        print("Opção inválida! Tente novamente.")
