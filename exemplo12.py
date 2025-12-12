print("Faça um algoritmo que leia a idade de uma pessoa expressa em anos, meses e dias e escreva a idade dessa pessoa expressa apenas em dias. Considerar ano com 365 dias e mês com 30 dias")

anos = int(input("Digite seus anos de vida: "))
meses = int(input("Digite seus meses de vida desde o último aniversario: "))
dias = int(input("Digite os últimos dias desde o último aniversario: "))



qtd_dias_ ano = (anos * 365)  
qtd_dias_mes = (meses * 30 )
qtd_dias_vividos = qtd_dias_ano + qtd_dias_mes + dias
print("a qtd dos dias vividos é", qtd_dias_vividos)