dia = int(input("Digite um número para ver a semana: "))

match dia:
    case 1:
        print("Segunda")
    case 2:
        print("Terça")
    case 3:
        print("Quarta")
    case 4:
        print("Quinta")
    case 5:
        print("Sexta")
    case 6:
        print("Sabádo")
    case 7:
       print("domingo")
    case _:
        print("Valor inválido")