dia = int(input("Digite o número dia da semana: "))

mes = int(input("Digite o número do mês"))

match dia:
    case 1|2|4|5 if mes == 4:
        print("Um dia de abril")
    case 1|2|3|4|5 if mes == 5:
        print("Um dia na semana de maio")
    case _:
        print("Número inválido")