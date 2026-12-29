import random

print("=== DESAFIO DE MATEMÁTICA RÁPIDA ===")
print("Tens 5 perguntas. Consegues acertar todas?")

pontos = 0

for i in range(1, 6):
    a = random.randint(1, 20)
    b = random.randint(1, 10)
    operacao = random.choice(["+", "-", "x"])

    if operacao == "+":
        certa = a + b
    elif operacao == "-":
        certa = a - b
    else:
        certa = a * b

    print(f"\nPergunta {i}/5: Quanto é {a} {operacao} {b}?")
    resposta = input("Tua resposta: ")

    if resposta.isdigit() and int(resposta) == certa:
        print("Certa! 🎉")
        pontos += 1
    else:
        print(f"Errada! Era {certa}. Tenta a próxima!")

print(f"\nFizeste {pontos}/5 pontos!")
if pontos == 5:
    print("Perfeito! És um génio da matemática! 🏆")
elif pontos >= 3:
    print("Muito bem! Continua assim! 💪")
else:
    print("Boa tentativa! Treina amanhã outra vez!")
