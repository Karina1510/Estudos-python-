#estrutura de descisão aninhada if elif 

print("Sistema escolar, aprovação ter feito trabalho e ter tirado pelo menos 8 média")

nota1 = float(input("Digite sua nota 1: "))
nota2 = float(input("digite Sua nota 2: "))
media = (nota1 + nota2) / 2
trabalho = (input("Concluiu o trabalho (sim ou nao): "))


if media >= 8 and trabalho == 'sim':
    print("Aprovado")

elif (media < 8 and trabalho == 'nao') or (media < 8 and trabalho == 'sim') :
    print("nao aprovado não tem trabalho feito ou media 8 9 ou 10")
    