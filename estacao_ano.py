#- Estação do ano Peça o número de um mês (1 a 12) e mostre a estação do ano correspondente (no Brasil): Dezembro, Janeiro, Fevereiro → Verão 
# Março, Abril, Maio → Outono
#  Junho, Julho, Agosto → Inverno
# Setembro, Outubro, Novembro → Primavera

mes = int(input("Digite o número do mês: "))

match mes:
    case 1 | 2 | 12:
        print("verão")
    case 3 | 4 | 5:
        print("Outono")
    case 6|7|8:
        print("Inverno")
    case 9|10|11:
        print("Primeveira")
    case _:
        print("O número não tem mês")