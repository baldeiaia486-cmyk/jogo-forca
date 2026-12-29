import random
import time

print("=== JOGO DA MEMÓRIA ===")
print("Vou mostrar números por 3 segundos. Tens de memorizar!")

nivel = 3
pontos = 0

while True:
    numeros = [str(random.randint(0, 9)) for _ in range(nivel)]
    codigo = " ".join(numeros)
    
    print(f"\nNível {nivel - 2} - Memoriza: {codigo}")
    time.sleep(3)
    print("\n" * 20)
    
    resposta = input("Quais eram os números? (ex: 1 2 3): ")
    
    if resposta.strip() == codigo:
        print("Acertaste! Tens boa memória! 🎉")
        pontos += 1
        nivel += 1
        print(f"Pontos: {pontos} | Próximo nível é mais difícil!")
    else:
        print(f"Errada! Era: {codigo}")
        print(f"Fizeste {pontos} pontos! Bom jogo!")
        break
