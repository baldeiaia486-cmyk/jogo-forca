print("=== CONTADOR DE TEXTO ===")

while True:
    texto = input("\nEscreve uma frase (ou escreve sair): ")
    if texto.lower() == "sair":
        print("Até amanhã! 👋")
        break

    palavras = len(texto.split())
    letras = len(texto.replace(" ", ""))
    vogais = sum(1 for letra in texto.lower() if letra in "aeiouáéíóúãõ")

    print(f"Palavras: {palavras}")
    print(f"Letras: {letras}")
    print(f"Vogais: {vogais}")
    print(f"Frase ao contrário: {texto[::-1]}")
