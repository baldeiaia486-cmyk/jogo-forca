import random
numero = random.randint(1, 10)
print("Adivinha o número de 1 a 10!")
for tentativa in range(3):
    chute = int(input(f"Tentativa {tentativa+1}/3: "))
    if chute == numero:
        print("Acertaste! 🎉")
        break
    elif chute < numero:
        print("É maior!")
    else:
        print("É menor!")
else:
    print(f"Era o {numero}. Tenta outra vez!")
