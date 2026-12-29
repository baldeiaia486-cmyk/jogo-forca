saldo = 0
print("=== MEU COFRINHO DIGITAL ===")

while True:
    print(f"\nTeu saldo: {saldo} FCFA")
    print("1 - Guardar dinheiro")
    print("2 - Tirar dinheiro")
    print("3 - Sair")
    opcao = input("Escolhe: ")

    if opcao == "1":
        valor = input("Quanto queres guardar? ")
        if valor.isdigit():
            saldo += int(valor)
            print(f"Guardaste {valor}! ✅")
        else:
            print("Escreve só números!")
    elif opcao == "2":
        valor = input("Quanto queres tirar? ")
        if not valor.isdigit():
            print("Escreve só números!")
        elif int(valor) > saldo:
            print("Não tens tanto no cofrinho!")
        else:
            saldo -= int(valor)
            print(f"Tiraste {valor}! 💸")
    elif opcao == "3":
        print(f"Saíste com {saldo} FCFA guardados! Até amanhã! 👋")
        break
    else:
        print("Escolhe 1, 2 ou 3!")
