import random
import time

print("=== CORRIDA DE TARTARUGAS ===")
print("Escolhe a tua tartaruga: 1, 2 ou 3")

escolha = input("Qual queres? ")
if escolha not in ["1", "2", "3"]:
    print("Escolhe só 1, 2 ou 3!")
else:
    escolha = int(escolha)
    posicoes = [0, 0, 0]

    while max(posicoes) < 20:
        for i in range(3):
            posicoes[i] += random.randint(1, 3)
            print(f"Tartaruga {i+1}: " + "-" * posicoes[i] + "🐢")
        print()
        time.sleep(0.5)

    vencedora = posicoes.index(max(posicoes)) + 1
    print(f"A tartaruga {vencedora} ganhou! 🏆")

    if escolha == vencedora:
        print("Acertaste! A tua tartaruga é a mais rápida! 🎉")
    else:
        print(f"Escolheste a {escolha}. Tenta outra vez! 💪")
