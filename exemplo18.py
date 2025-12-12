#16) As maçãs custam R$ 1,30 cada se forem compradas menos de uma dúzia, e R$ 1,00 se forem compradas pelo menos 12. Escreva um programa que leia o número de maçãs compradas, calcule e escreva o custo total da compra. 

compra = int(input("Digite quantas maçãs você comprou: "))

if compra <= 12:
    valorFinal = (compra * 1.30)
    print("O valor final é de R$ ", valorFinal)
else:
    valorFinal = (compra * 1.00)
    print("O valor final é de R$ ", valorFinal)