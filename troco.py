print("=== CALCULADORA DE TROCO ===")
print("Para nunca errares o troco no mercado!")

while True:
    preco = input("\nPreço da compra em FCFA (ou escreve sair): ")
    if preco.lower() == "sair":
        print("Até amanhã! 👋")
        break
    if not preco.isdigit():
        print("Escreve só números!")
        continue

    pago = input("Quanto o cliente pagou? ")
    if not pago.isdigit():
        print("Escreve só números!")
        continue

    preco = int(preco)
    pago = int(pago)

    if pago < preco:
        print(f"Faltam {preco - pago} FCFA! O cliente tem de pagar mais!")
    elif pago == preco:
        print("Pagou certinho! Sem troco! ✅")
    else:
        troco = pago - preco
        print(f"Troco a dar: {troco} FCFA 💰")

        notas = [10000, 5000, 2000, 1000, 500, 250, 100, 50, 25]
        for nota in notas:
            qtd = troco // nota
            if qtd > 0:
                print(f"  {qtd} x {nota} FCFA")
                troco = troco % nota
