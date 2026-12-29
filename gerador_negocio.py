import random

print("=== GERADOR DE NOMES DE NEGÓCIO ===")

inicio = ["Super", "Mega", "Bissau", "Guiné", "Dja", "Kriol", "Sol", "Estrela"]
meio = ["Tech", "Shop", "Food", "Style", "Market", "Salão", "Loja", "Express"]
fim = ["", "GB", "Premium", "Center", "Pro", "2026"]

while True:
    nome = f"{random.choice(inicio)} {random.choice(meio)} {random.choice(fim)}".strip()
    print(f"\nIdeia: {nome} ✨")
    outra = input("Queres outra ideia? (sim / sair): ").lower()
    if outra == "sair":
        print("Boa sorte com o teu negócio! Até amanhã! 👋")
        break
