# ENTRADA

list = []

# Adicionar pessoas 


def add_pessoa():
    print("Adicionar pessoa")
    nome = input("Digite seu Nome: ").title()
    idade = int(input("Digite sua Idade: "))
    cidade = input("Digite sua Cidade: ").title
    cargo = input("Digite seu Cargo: ").title
    pessoa = [nome, idade, cidade, cargo]
    list.append(pessoa)
    print("Pessoa cadastrada com sucesso!")

# Listar pessoas


def listar_pessoas():
    print("Listar pessoas")
    if len(list) == 0:
        print("Nenhuma pessoa cadastrada.")
    else:
        for i, pessoa in enumerate(list):
            print(f"{i + 1}. Nome: {pessoa[0]}, Idade: {pessoa[1]}, Cidade: {pessoa[2]}, Cargo: {pessoa[3]}")

# Buscar pessoa por nome


def buscar_pessoa():
    print("Buscar pessoa por nome")
    nome_busca = input("Digite o nome da pessoa que deseja buscar: ")
    encontrados = [pessoa for pessoa in list if pessoa[0].lower() == nome_busca.lower()]
    if encontrados:
        for pessoa in encontrados:
            print(f"Nome: {pessoa[0]}, Idade: {pessoa[1]}, Cidade: {pessoa[2]}, Cargo: {pessoa[3]}")
    else:
        print("Pessoa não encontrada.")
    
# Remover pessoa


def remover_pessoa():
    print("Remover pessoa")
    nome_remove = input("Digite o nome da pessoa que deseja remover: ")
    for pessoa in list:
        if pessoa[0].lower() == nome_remove.lower():
            list.remove(pessoa)
            print("Pessoa removida com sucesso!")
            return
    print("Pessoa não encontrada.")

# Atualizar pessoa


def atualizar_pessoa():
    print("Atualizar pessoa")
    nome_atualiza = input("Digite o nome da pessoa que deseja atualizar: ")

    for pessoa in list:
        if pessoa[0].lower() == nome_atualiza.lower():
            novo_nome = input("Digite o novo Nome (deixe em branco para manter o atual): ")
            nova_idade = input("Digite a nova Idade (deixe em branco para manter a atual): ")
            nova_cidade = input("Digite a nova Cidade (deixe em branco para manter a atual): ")
            novo_cargo = input("Digite o novo Cargo (deixe em branco para manter o atual): ")

            if novo_nome:
                pessoa[0] = novo_nome
            if nova_idade:
                pessoa[1] = int(nova_idade)
            if nova_cidade:
                pessoa[2] = nova_cidade
            if novo_cargo:
                pessoa[3] = novo_cargo

            print("Pessoa atualizada com sucesso!")
            return

# Se nenhuma pessoa foi encontrada, esta linha será executada
    print("Pessoa não encontrada.")
# Menu principal


def menu():
    while True:
        print("\nMenu:")
        print("1. Adicionar pessoa")
        print("2. Listar pessoas")
        print("3. Buscar pessoa por nome")
        print("4. Remover pessoa")
        print("5. Atualizar pessoa")
        print("6. Sair")
        escolha = input("Escolha uma opção: ")
        if escolha == '1':
            add_pessoa()
        elif escolha == '2':
            listar_pessoas()
        elif escolha == '3':
            buscar_pessoa()
        elif escolha == '4':
            remover_pessoa()
        elif escolha == '5':
            atualizar_pessoa()
        elif escolha == '6':
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Rodar o menu


if __name__ == "__main__":
    menu()