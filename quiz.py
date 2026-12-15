print("=== QUIZ - TESTA O TEU CONHECIMENTO ===")

perguntas = [
    ("Qual é a capital da Guiné-Bissau? ", "bissau"),
    ("Quanto é 7 x 8? ", "56"),
    ("Qual é a cor do céu de dia? ", "azul"),
]

pontos = 0
for pergunta, resposta_certa in perguntas:
    resposta = input(pergunta).lower().strip()
    if resposta == resposta_certa:
        print("Certa! 🎉")
        pontos += 1
    else:
        print(f"Errada! Era: {resposta_certa}")

print(f"\nFizeste {pontos}/3 pontos!")
if pontos == 3:
    print("Perfeito! És um génio! 🏆")
elif pontos >= 1:
    print("Boa! Continua assim!")
else:
    print("Tenta outra vez, vais conseguir!")
