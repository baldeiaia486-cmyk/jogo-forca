from datetime import date

hoje = date.today()
ano_novo = date(hoje.year + 1, 1, 1)
faltam = (ano_novo - hoje).days

print("=== CONTAGEM PARA O ANO NOVO ===")
print(f"Hoje é: {hoje}")
print(f"Faltam {faltam} dias para {ano_novo.year}! 🎆")

if faltam == 0:
    print("É HOJE! Feliz Ano Novo! 🎉")
elif faltam <= 7:
    print("Está quase! Prepara a festa! 🥳")
else:
    print("Ainda dá tempo de fazer muitos projetos! 💪")

desejo = input("\nQual é o teu desejo para o ano novo? ")
print(f"Boa! Vais conseguir: {desejo} ✨")
