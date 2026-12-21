contactos = {}
print("=== MINHA AGENDA DE CONTACTOS ===")

while True:
    print("\n1 - Ver contactos")
    print("2 - Adicionar contacto")
    print("3 - Procurar contacto")
    print("4 - Sair")
    opcao = input("Escolhe: ")

    if opcao == "1":
        if not contactos:
            print("Agenda vazia ainda!")
        else:
            for nome, numero in contactos.items():
                print(f"{nome}: {numero}")
    elif opcao == "2":
        nome = input("Nome: ")
        numero = input("Número: ")
        contactos[nome] = numero
        print(f"{nome} guardado! ✅")
    elif opcao == "3":
        nome = input("Quem queres procurar? ")
        if nome in contactos:
            print(f"{nome}: {contactos[nome]}")
        else:
            print("Não encontrei esse contacto!")
    elif opcao == "4":
        print("Até amanhã! 👋")
        break
    else:
        print("Escolhe 1, 2, 3 ou 4!")
