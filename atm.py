print("=== CAIXA MULTIBANCO ===")
pin_certo = "1234"
saldo = 25000

pin = input("Escreve o teu PIN de 4 números: ")
if pin != pin_certo:
    print("PIN errado! Cartão bloqueado! ❌")
else:
    print("Bem-vindo! ✅")
    while True:
        print(f"\nTeu saldo: {saldo} FCFA")
        print("1 - Levantar dinheiro")
        print("2 - Depositar dinheiro")
        print("3 - Ver saldo")
        print("4 - Sair")
        opcao = input("Escolhe: ")

        if opcao == "1":
            valor = input("Quanto queres levantar? ")
            if not valor.isdigit():
                print("Escreve só números!")
            elif int(valor) > saldo:
                print("Não tens tanto dinheiro!")
            else:
                saldo -= int(valor)
                print(f"Levantaste {valor} FCFA 💸")
        elif opcao == "2":
            valor = input("Quanto queres depositar? ")
            if not valor.isdigit():
                print("Escreve só números!")
            else:
                saldo += int(valor)
                print(f"Depositaste {valor} FCFA ✅")
        elif opcao == "3":
            print(f"Saldo atual: {saldo} FCFA 💰")
        elif opcao == "4":
            print("Tira o teu cartão. Até amanhã! 👋")
            break
        else:
            print("Escolhe 1, 2, 3 ou 4!")
