print("=== CALCULADORA DE MÉDIA ESCOLAR ===")

nome = input("Teu nome: ")
notas = []

while True:
    nota = input("Escreve uma nota de 0 a 20 (ou fim): ")
    if nota.lower() == "fim":
        break
    try:
        nota = float(nota)
    except:
        print("Escreve só números!")
        continue
    if nota < 0 or nota > 20:
        print("A nota tem de ser de 0 a 20!")
        continue
    notas.append(nota)
    print(f"Nota {nota} guardada! Total: {len(notas)}")

if not notas:
    print("Não puseste nenhuma nota!")
else:
    media = sum(notas) / len(notas)
    print(f"\n{nome}, a tua média é: {media:.1f}")
    if media >= 14:
        print("Muito bem! Passaste com boa nota! 🏆")
    elif media >= 10:
        print("Passaste! Continua assim! 🎉")
    else:
        print("Não foi desta vez. Estuda mais, vais conseguir! 💪")
