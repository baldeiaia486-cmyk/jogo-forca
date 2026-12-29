from datetime import date

print("=== CALCULADORA DE IDADE ===")

ano = int(input("Em que ano nasceste? (ex: 2005): "))
mes = int(input("Em que mês? (1 a 12): "))
dia = int(input("Em que dia? (1 a 31): "))

nascimento = date(ano, mes, dia)
hoje = date.today()

idade = hoje.year - nascimento.year
if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
    idade -= 1

dias_vividos = (hoje - nascimento).days

print(f"\nTens {idade} anos! 🎉")
print(f"Já viveste {dias_vividos} dias!")
print(f"São mais ou menos {dias_vividos * 24} horas de vida!")

if idade >= 18:
    print("Já és maior de idade! 💪")
else:
    print(f"Faltam {18 - idade} anos para os 18!")
