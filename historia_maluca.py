import random

print("=== GERADOR DE HISTÓRIAS MALUCAS ===")

herois = ["um papagaio falante", "uma cabra corajosa", "um robô de Bissau", "uma tartaruga rápida"]
lugares = ["no mercado de Bandim", "na ilha de Bubaque", "em cima de uma mangueira", "dentro de um táxi"]
acoes = ["encontrou um tesouro de amendoim", "aprendeu a dançar", "salvou o dia com um sorriso", "ganhou um jogo de futebol"]
finais = ["e todos aplaudiram! 🎉", "e virou lenda! 🏆", "e comeu manga para celebrar! 🥭"]

while True:
    historia = f"Um dia, {random.choice(herois)} estava {random.choice(lugares)} e {random.choice(acoes)}, {random.choice(finais)}"
    print(f"\n{historia}")

    outra = input("\nQueres outra história? (sim / sair): ").lower()
    if outra == "sair":
        print("Até amanhã, contador de histórias! 👋")
        break
