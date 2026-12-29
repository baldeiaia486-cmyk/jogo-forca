print("=== CONVERSOR DE MOEDAS ===")
print("1 FCFA = 0.0015 Euro | 1 FCFA = 0.0017 Dólar")

while True:
    print("\n1 - FCFA para Euro")
    print("2 - FCFA para Dólar")
    print("3 - Euro para FCFA")
    print("4 - Sair")
    opcao = input("Escolhe: ")

    if opcao == "4":
        print("Até amanhã! 👋")
        break

    if opcao not in ["1", "2", "3"]:
        print("Escolhe 1, 2, 3 ou 4!")
        continue

    valor = input("Quanto? ")
    if not valor.isdigit():
        print("Escreve só números!")
        continue

    valor = int(valor)
    if opcao == "1":
        print(f"{valor} FCFA = {valor * 0.0015:.2f} Euros 💶")
    elif opcao == "2":
        print(f"{valor} FCFA = {valor * 0.0017:.2f} Dólares 💵")
    else:
        print(f"{valor} Euros = {valor * 656:.0f} FCFA 💰")
