numero1 = int(input("Digite o número 1: "))
numero2 = int(input("Digite o número 2: "))
sinal = input("Digite o operador da conta: ")


match sinal:
    case "+":
      Calcular = numero1 + numero2
      print("o cálculo dos números é uma soma e da", Calcular)
    case "-":
        Calcular = numero1 - numero2
        print("O cálculo dos número é uma subtração e da", Calcular)
    case "*":
        Calcular = numero1 * numero2
        print("O cálculo dos número é uma multiplicação e da", Calcular)
    case "/" if numero2 == 0:
        print("não é possível calcular")  
    case "/":
        print("O cálculo dos número é uma divisão e da ", Calcular) 
    case _:
        print("O caracter não é um operdaor de fazer contas")