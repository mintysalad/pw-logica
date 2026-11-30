import random

senha = random.randit(1,20)
tentativas = 0

print("Pensei em um número de 1 a 20. Tente adivinhar!")

while True:
    palpite =int(input("\nSeu palpite: "))
    tentativas += 1

    if palpite == senha:
        print(f"Acertou em {tentativas} tentativas!")
        break
    elif palpite < senha:
        print("Muito baixo! Número maior.")
    else:
        print("Muito alto! Número menor.")

if tentativas <= 3:
    print("Excelente! Você é muito bom.")
elif tentativas <= 6:
    print("Nada mal!")
else:
    print("Foi difícil, hein!")