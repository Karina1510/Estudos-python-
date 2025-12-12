#f) Elaborar um programa que apresente como resultado o valor de uma potência de uma base qualquer elevada a um expoente qualquer, ou seja, de BE, em que B é o valor da base e E o valor do expoente. Observe que neste exercício não pode ser utilizado o operador de exponenciação do portuguol (^). 

base = int(input("Digite um número base: "))
expoente = int(input("Digite um nú eor para ser o expoente: "))

while expoente < base:
    base = base * 