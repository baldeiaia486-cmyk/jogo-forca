import random

print("=== GERADOR DE USERNAME ===")
nome = input("Escreve o teu nome: ").lower().replace(" ", "")

estilos = ["pro", "gb", "official", "king", "star", "boss", "07", "2026", "x", "oficial"]
simbolos = ["_", ".", ""]

while True:
    username = f"{nome}{random.choice(simbolos)}{random.choice(estilos)}{random.randint(1, 99)}"
    print(f"\nIdeia: @{username}")

    outra = input("Queres outra ideia? (sim / sair): ").lower()
    if outra == "sair":
        print("Boa! Usa o teu favorito! Até amanhã! 👋")
        break
