import random

print("=== CAÇA AO TESOURO ===")
print("O tesouro está escondido numa grelha 3x3!")
print("Linhas: 1, 2, 3 | Colunas: 1, 2, 3")
print("Tens 4 tentativas para encontrar!")

tesouro_linha = random.randint(1, 3)
tesouro_coluna = random.randint(1, 3)

for tentativa in range(1, 5):
    print(f"\nTentativa {tentativa}/4")
    linha = input("Qual linha? (1-3): ")
    coluna = input("Qual coluna? (1-3): ")

    if not linha.isdigit() or not coluna.isdigit():
        print("Escreve só números de 1 a 3!")
        continue

    linha = int(linha)
    coluna = int(coluna)

    if linha == tesouro_linha and coluna == tesouro_coluna:
        print("ENCONTRASTE O TESOURO! 💎🎉🏆")
        break
    else:
        if linha < tesouro_linha:
            print("O tesouro está mais para BAIXO! ⬇️")
        elif linha > tesouro_linha:
            print("O tesouro está mais para CIMA! ⬆️")
        if coluna < tesouro_coluna:
            print("O tesouro está mais para a DIREITA! ➡️")
        elif coluna > tesouro_coluna:
            print("O tesouro está mais para a ESQUERDA! ⬅️")
else:
    print(f"\nAcabaram as tentativas! O tesouro estava em {tesouro_linha}, {tesouro_coluna}. Tenta outra vez!")
