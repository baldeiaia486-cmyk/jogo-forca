import random
import string

print("=== GERADOR DE SENHA SEGURA ===")

while True:
    tamanho = input("\nQuantos caracteres? (ex: 12, ou escreve sair): ")
    if tamanho.lower() == "sair":
        print("Guarda bem as tuas senhas! Até amanhã! 👋")
        break

    if not tamanho.isdigit():
        print("Escreve só números!")
        continue

    tamanho = int(tamanho)
    if tamanho < 6:
        print("Muito curta! Usa pelo menos 6.")
        continue

    caracteres = string.ascii_letters + string.digits + "!@#$%"
    senha = "".join(random.choice(caracteres) for _ in range(tamanho))

    print(f"\nTua senha: {senha} 🔐")
    print("Não partilhes com ninguém!")
