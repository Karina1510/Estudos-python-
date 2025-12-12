#17) Ler as notas da 1a. e 2a. avaliações de um aluno. Calcular a média aritmética simples e escrever uma mensagem que diga se o aluno foi ou não aprovado (considerar que nota igual ou maior que 6 o aluno é aprovado). Escrever também a média calculada.

print("média escola")

nota1prova = float(input("Digite a nota 1: "))
nota2trabalho = float(input("Digite a nota 2: "))

media = (nota1prova + nota2trabalho)/2

if media >= 6:
    print("Aprovado sua nota é ", media)
else:
    print(" Não aprovado sua nota é", media)