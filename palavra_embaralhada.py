import random

palavras = ["bissau", "python", "futebol", "escola", "banana", "computador", "amizade", "musica"]

print("=== JOGO DA PALAVRA EMBARALHADA ===")
print("Adivinha a palavra certa! Tens 5 rondas.")

pontos = 0
for ronda in range(1, 6):
    palavra = random.choice(palavras)
    letras = list(palavra)
    random.shuffle(letras)
    embaralhada = "".join(letras)

    print(f"\nRonda {ronda}/5: {embaralhada}")
    resposta = input("Que palavra é esta? ").lower().strip()

    if resposta == palavra:
        print("Acertaste! 🎉")
        pontos += 1
    else:
        print(f"Errada! Era: {palavra}")

print(f"\nFizeste {pontos}/5 pontos!")
if pontos == 5:
    print("Perfeito! És mestre das palavras! 🏆")
elif pontos >= 3:
    print("Muito bem! Continua assim! 💪")
else:
    print("Boa tentativa! Amanhã fazes melhor!")
