#27) Ler um valor e escrever se é positivo, negativo ou zero.

numero = int(input("Digite um número: "))

if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("ZERO")