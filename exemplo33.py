# d) Apresentar todos os valores numéricos inteiros ímpares situados na faixa de 0 a 20. Para verificar se o número é ímpar, efetuar dentro da malha a verificação lógica desta condição com a instrução , perguntando se o número é ímpar; sendo, mostre-o; não sendo,passe para o próximo passo. 

contador = 1
numero = 0

while contador < 21:
    if numero % 2 == 1:
        print(contador)
    contador = contador + 1