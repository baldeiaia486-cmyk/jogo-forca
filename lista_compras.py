print("=== MINHA LISTA DE COMPRAS ===")
print("Escreve o nome e o preço. Escreve 'fim' para terminar.")

compras = []
total = 0

while True:
    nome = input("\nO que queres comprar? (ou fim): ")
    if nome.lower() == "fim":
        break
    if nome.strip() == "":
        continue
    preco = input(f"Preço de {nome} em FCFA: ")
    if not preco.isdigit():
        print("Escreve só números para o preço!")
        continue
    preco = int(preco)
    compras.append((nome, preco))
    total += preco
    print(f"{nome} adicionado! Total até agora: {total} FCFA")

print("\n--- TUA LISTA ---")
for nome, preco in compras:
    print(f"{nome}: {preco} FCFA")
print(f"\nTOTAL A PAGAR: {total} FCFA 💰")
print("Boas compras! 👋")
