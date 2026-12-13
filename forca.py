print("Jogo da Forca 🎯")

palavra = "bissau"
descoberta = ["_"] * len(palavra)
tentativas = 6

while tentativas > 0 and "_" in descoberta:
    print("\nPalavra: " + " ".join(descoberta))
    print(f"Tentativas: {tentativas}")
    letra = input("Diz uma letra: ").lower()

    if letra in palavra:
        print("Acertaste! ✅")
        for i in range(len(palavra)):
            if palavra[i] == letra:
                descoberta[i] = letra
    else:
        print("Erraste! ❌")
        tentativas -= 1

if "_" not in descoberta:
    print(f"\nGanhaste! A palavra era {palavra} 🎉")
else:
    print(f"\nPerdeste! A palavra era {palavra} 😅 Tenta outra vez!")

