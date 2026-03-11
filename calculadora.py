def soma():
    numeros =  input("Digite os número separados por (+) para fazermos as somas: ")
    remocao_do_mais = numeros.split("+")
    cvpi = [int(n.strip()) for n in remocao_do_mais]

    return sum(cvpi)

def subtracao():
    numeros = input("Digite o números separados por (-) para subtração: ")
    removedo_menos = numeros.split("-")
    cvpi = [int(n.strip()) for n in removedo_menos]
    resultado = cvpi[0]

    for n in cvpi[1:]:
        resultado -= n

    return resultado

def multiplicar():
    numeros = input("Digite os números separados por (x) para multiplcar: ")
    remover_x = numeros.split("x")
    cvpi = [int(n.strip()) for n in remover_x]
    
    resultado = 1

    for n in cvpi:
        resultado *= n 

    return resultado

def divisao(a, b):
    if a < b: return 0
    return a / b

def calculadora():
    print("Bem-vindo a calculadora")
    print("Selecione uma operação:")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Sair")

    while True:
        opcao = input("Digite uma opção: ")

        if opcao == "5":
            print("Encerrando o programa...")
            break

        if opcao not in ["1", "2", "3", "4", "5"]:
            print("Opção inválida! Tente novamente.")
            continue
        
        if opcao == "1":
            resultado = soma()
            print(f"O resultado é: {resultado}")

        if opcao == "2":
            resultado = subtracao()
            print(f"O resultado é: {resultado}")

        if opcao == "3":
            resultado = multiplicar()
            print(f"O resultado é: {resultado}")

        if opcao == "4":
            a = int(input("Digite o dividendo: "))
            b = int(input("Dígite o divisor: "))
            resultado = divisao(a, b)
            print(f"O resultado é: {resultado}")

if __name__ == "__main__":
    calculadora()



