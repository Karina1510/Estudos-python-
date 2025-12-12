#1. Cálculo de Desconto Simples Objetivo: Ler o preço original de um produto e um percentual de desconto. Calcular e exibir o valor do desconto e o preço final do produto.

print("Loja")

precoOriginal = float(input("O preço original do produto: "))

percentualDesconto= float(input("O percentual que será aplicado no produto: "))

desconto = precoOriginal * (percentualDesconto/100)

precoFinal = precoOriginal - desconto

print("O valor final do produto é de ", precoFinal, " e sem desconto é ", precoOriginal)