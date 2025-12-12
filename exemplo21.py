#19) Ler dois valores (considere que não serão lidos valores iguais) e escrever o maior deles. 


print("valores")

valor1 = int(input("Digite um número: "))
valor2 = int(input("Digite um outro número: "))

if valor1 > valor2:
    print("o valor 1 ", valor1, " é maior que ", valor2)
    
else:
    print("o valor 2 ", valor2, " é maior que ", valor1)