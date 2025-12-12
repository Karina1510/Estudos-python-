#18) Ler o ano atual e o ano de nascimento de uma pessoa. Escrever uma mensagem que diga se ela poderá ou não votar este ano (não é necessário considerar o mês em que a pessoa nasceu). 

anoatual = int(input("Digite o ano atual: "))

anonascimento = int(input("Digite o ano nascimento: "))

idade = anoatual - anonascimento

if idade < 16:
    print("não pode votar sua idade é ", idade)
elif idade == 16:
    print("pode votar mas é opcional sua idade é ", idade)
else:
    print("Voto obrigatório!! sua idade é ", idade)