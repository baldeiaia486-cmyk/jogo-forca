import random
opcoes = ["pedra", "papel", "tesoura"]
print("Pedra, Papel, Tesoura!")
print("Escreve pedra, papel ou tesoura (ou sair)")

while True:
    voce = input("Tua jogada: ").lower()
    if voce == "sair":
        print("Até amanhã! 👋")
        break
    if voce not in opcoes:
        print("Escreve só pedra, papel ou tesoura!")
        continue
    pc = random.choice(opcoes)
    print(f"Computador: {pc}")
    if voce == pc:
        print("Empate!")
    elif (voce == "pedra" and pc == "tesoura") or (voce == "papel" and pc == "pedra") or (voce == "tesoura" and pc == "papel"):
        print("Ganhaste! 🎉")
    else:
        print("Perdeste! Tenta outra vez!")
