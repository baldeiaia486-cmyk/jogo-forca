print("=== QUIZ DA GUINÉ-BISSAU ===")
print("Vamos ver quanto sabes do teu país!")

perguntas = [
    ("1. Qual é a capital da Guiné-Bissau? ", "bissau"),
    ("2. Qual é a língua oficial? ", "português"),
    ("3. Qual é a moeda da Guiné-Bissau? ", "fcfa"),
    ("4. Quantos meses tem um ano? ", "12"),
    ("5. Qual é a cor da bandeira que está no meio? ", "verde"),
]

pontos = 0
for pergunta, certa in perguntas:
    resposta = input(pergunta).lower().strip()
    if resposta == certa:
        print("Certa! 🎉")
        pontos += 1
    else:
        print(f"Errada! Era: {certa}")

print(f"\nFizeste {pontos}/5 pontos!")
if pontos == 5:
    print("Perfeito! És 100% guineense! 🏆🇬🇼")
elif pontos >= 3:
    print("Muito bem! Sabes muito! 💪")
else:
    print("Boa tentativa! Amanhã fazes melhor!")
