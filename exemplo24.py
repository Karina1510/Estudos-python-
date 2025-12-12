#28) Ler 3 valores (considere que não serão informados valores iguais) e escrever o maior deles. 

numero1 = int(input("Digite um número 1: "))
numero2 = int(input("Digite um número 2: "))
numero3 = int(input("Digite um número 3: "))

if numero1 > numero2 and numero1 > numero3:
    print("o numero 1 é maior que 2 e 3")

elif numero2 > numero1 and  numero2 > numero3:
    print("o numero 2 é maior que 2 e 3")
else:
    print("o numero 3 é maior que 2 e 1")