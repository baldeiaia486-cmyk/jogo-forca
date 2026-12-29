import time

print("=== MEU TEMPORIZADOR ===")

segundos = input("Quantos segundos queres contar? (ex: 10): ")

if not segundos.isdigit():
    print("Escreve só números!")
else:
    segundos = int(segundos)
    print(f"\nA contar {segundos} segundos...")

    for i in range(segundos, 0, -1):
        print(f"{i}...")
        time.sleep(1)

    print("\nTEMPO ACABOU! ⏰🎉")
    print("Bip bip bip! Acabou!")
