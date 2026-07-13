def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a / b


def mostrar_menu():
    print("\n" + "=" * 40)
    print("      CALCULADORA PYTHON")
    print("=" * 40)
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")


def ler_numero(texto):
    while True:
        try:
            return float(input(texto))
        except ValueError:
            print("Digite um número válido.")


while True:
    mostrar_menu()

    opcao = input("\nEscolha uma opção: ")

    if opcao == "0":
        print("\nObrigado por utilizar a calculadora!")
        break

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida.")
        continue

    numero1 = ler_numero("Primeiro número: ")
    numero2 = ler_numero("Segundo número: ")

    try:
        if opcao == "1":
            resultado = somar(numero1, numero2)
            operacao = "+"

        elif opcao == "2":
            resultado = subtrair(numero1, numero2)
            operacao = "-"

        elif opcao == "3":
            resultado = multiplicar(numero1, numero2)
            operacao = "*"

        else:
            resultado = dividir(numero1, numero2)
            operacao = "/"

        print(f"\nResultado: {numero1} {operacao} {numero2} = {resultado}")

    except ZeroDivisionError as erro:
        print(f"\nErro: {erro}")