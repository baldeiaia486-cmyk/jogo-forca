print("=== DETECTOR DE NÚMERO PRIMO ===")
print("Um número primo só divide por 1 e por ele mesmo.")
print("Exemplos: 2, 3, 5, 7, 11, 13...")

while True:
    numero = input("\nEscreve um número (ou escreve sair): ")
    if numero.lower() == "sair":
        print("Até amanhã! 👋")
        break

    if not numero.isdigit():
        print("Escreve só números!")
        continue

    numero = int(numero)

    if numero < 2:
        print(f"{numero} não é primo!")
        continue

    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            print(f"{numero} não é primo! Divide por {i}.")
            break

    if primo:
        print(f"{numero} É PRIMO! 🎉")
