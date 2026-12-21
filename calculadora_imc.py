print("=== CALCULADORA DE IMC ===")

while True:
    print("\nEscreve sair para terminar")
    peso = input("Teu peso em kg (ex: 65): ")
    if peso.lower() == "sair":
        print("Até amanhã! 👋")
        break

    altura = input("Tua altura em metros (ex: 1.70): ")
    if altura.lower() == "sair":
        print("Até amanhã! 👋")
        break

    try:
        peso = float(peso)
        altura = float(altura)
    except:
        print("Escreve só números! Ex: 65 e 1.70")
        continue

    imc = peso / (altura * altura)
    print(f"\nTeu IMC é: {imc:.1f}")

    if imc < 18.5:
        print("Abaixo do peso - Cuida bem da tua alimentação! 🍌")
    elif imc < 25:
        print("Peso normal - Muito bem! 🎉")
    elif imc < 30:
        print("Acima do peso - Mexe-te um pouco mais! 🚶")
    else:
        print("Obesidade - Fala com um médico, vais conseguir! 💪")
