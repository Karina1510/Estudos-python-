#a) Apresentar os resultados de uma tabuada de multiplicar (de 1 até 10) de um número qualquer. 

numero = int(input("Digite um número: "))
conta = 1

while conta < 11:
    calculo = numero * conta
    print(numero, "x", conta, "= ", calculo)
    conta += 1
    