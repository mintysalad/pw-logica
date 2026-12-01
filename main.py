def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def dividir(a, b):
    if b and a == 0:
        return None
    return a / b

def multiplicar(a, b):
    return a * b

print("==== CALCULADORA ====")
print("1 - Somar ")
print("2 - Subtrair")
print("3 - Multiplicar ")
print("4 - Dividir")

opcao = input("Escolha sua opção: ")
a = float(input("Escolha um número: "))
b = float(input("Escolha um número: "))

if opcao == "1":
    print(f"Resultado: {somar(a, b)}")
elif opcao == "2":
    print(f"Resultado: {subtrair(a, b)}")
elif opcao == "3":
    print(f"Resultado: {multiplicar(a, b)}")
elif opcao == "4":
    resultado = dividir(a, b)
    if resultado is None:
        print("Erro: divisão por zero!")    
    else:
        print(f"Resultado: {resultado}")
else:
    print("Opção inválida!")