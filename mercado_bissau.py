import random

produtos = ["Manga", "Amendoim", "Arroz", "Peixe", "Caju"]
bairros = ["Bandim", "Antula", "Bairro Militar", "Cuntum", "Varela"]

dinheiro = 5000
mochila = {}
for p in produtos:
    mochila[p] = 0

print("=== MERCADO DE BISSAU ===")
print("Começas com 5000 FCFA. Tens 10 dias!")
print("Compra barato, vende caro. No fim, quanto dinheiro tens?")

for dia in range(1, 11):
    bairro = random.choice(bairros)
    precos = {}
    for p in produtos:
        precos[p] = random.randint(100, 1000)

    print(f"\n--- DIA {dia}/10 em {bairro} ---")
    print(f"Teu dinheiro: {dinheiro} FCFA")
    print("Preços de hoje:")
    for i, p in enumerate(produtos, 1):
        print(f"{i} - {p}: {precos[p]} FCFA (tens {mochila[p]})")

    while True:
        print("\n1 - Comprar | 2 - Vender | 3 - Próximo dia")
        opcao = input("Escolhe: ")

        if opcao == "3":
            break
        if opcao not in ["1", "2"]:
            print("Escolhe 1, 2 ou 3!")
            continue

        num = input("Qual produto? (1 a 5): ")
        if num not in ["1", "2", "3", "4", "5"]:
            print("Escolhe de 1 a 5!")
            continue

        produto = produtos[int(num) - 1]
        preco = precos[produto]

        qtd = input("Quantos? ")
        if not qtd.isdigit():
            print("Escreve só números!")
            continue
        qtd = int(qtd)

        if opcao == "1":
            custo = preco * qtd
            if custo > dinheiro:
                print(f"Não tens dinheiro! Precisas de {custo} FCFA.")
            else:
                dinheiro -= custo
                mochila[produto] += qtd
                print(f"Compraste {qtd} {produto} por {custo} FCFA! ✅")
        else:
            if qtd > mochila[produto]:
                print(f"Só tens {mochila[produto]} {produto}!")
            else:
                ganho = preco * qtd
                dinheiro += ganho
                mochila[produto] -= qtd
                print(f"Vendeste {qtd} {produto} por {ganho} FCFA! 💰")

print("\n=== FIM DO JOGO ===")
print(f"Começaste com 5000 FCFA")
print(f"Terminaste com {dinheiro} FCFA")

if dinheiro > 5000:
    print(f"Lucraste {dinheiro - 5000} FCFA! És um grande comerciante! 🏆")
elif dinheiro == 5000:
    print("Ficaste igual! Tenta outra vez!")
else:
    print(f"Perdeste {5000 - dinheiro} FCFA. O mercado é difícil! Tenta outra vez! 💪")
