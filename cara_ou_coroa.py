import random

print("=== JOGO CARA OU COROA ===")

vitorias = 0
derrotas = 0

while True:
    print(f"\nPlacar: Tu {vitorias} x {derrotas} Computador")
    escolha = input("Cara ou Coroa? (ou escreve sair): ").lower()

    if escolha == "sair":
        print(f"Placar final: Tu {vitorias} x {derrotas} Computador")
        print("Até amanhã! 👋")
        break

    if escolha not in ["cara", "coroa"]:
        print("Escreve só cara ou coroa!")
        continue

    resultado = random.choice(["cara", "coroa"])
    print(f"Moeda caiu em: {resultado} 🪙")

    if escolha == resultado:
        print("Acertaste! 🎉")
        vitorias += 1
    else:
        print("Erraste! Tenta outra vez!")
        derrotas += 1
