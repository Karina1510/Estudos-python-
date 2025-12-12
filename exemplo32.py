#) Elaborar um programa que apresente no final o somatório dos valores pares existentes na faixa de 1 até 500. 

contador = 1
numero = 0

while contador < 501:
    if contador % 2 == 0:
        numero = numero + contador
    contador += 1
print(numero, " + ", contador, " = ", numero)