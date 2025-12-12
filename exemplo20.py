#18) Ler o ano atual e o ano de nascimento de uma pessoa. Escrever uma mensagem que diga se ela poderá ou não votar este ano (não é necessário considerar o mês em que a pessoa nasceu). 

print("Pode votar ou não")

anoAtual = int(input("Digite o ano atual: "))

anoNascimento = int(input("Digite o ano de nascimento: "))

idade = anoAtual - anoNascimento

if idade >= 16:
    print("Pode vota você tem ", idade, "anos")
else:
    print("Não pode vota você tem ", idade, "anos")