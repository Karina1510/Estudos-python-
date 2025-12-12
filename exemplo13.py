#votacao
#) Escreva um algoritmo para ler o número total de eleitores de um município, o número de votos brancos, nulos e válidos. Calcular e escrever o percentual que cada um representa em relação ao total de eleitores. 


print("Votação das cidades")

numeroTotalVotantes = int(input("A quantidade de eleitores total: "))

numeroTotalBrancos = int(input("A Quantidade de eleitores branco: "))

numeroTotalNulos = int(input("A quantidade de eleitores Nulos: "))

numeroTotalValidos = int(input("A quantidade de eleitores validos: "))

numeroTotalBrancosPorcentagem = ((numeroTotalBrancos/numeroTotalVotantes) * 100)

numeroTotalNulosPorcentagem = ((numeroTotalNulos/numeroTotalVotantes) * 100)

numeroTotalvalidosPorcentagem = ((numeroTotalValidos/numeroTotalVotantes) * 100)

print("A qtd de eleitores é de ", numeroTotalVotantes, "A porcentagem de votos brancos é de", numeroTotalBrancosPorcentagem, "%", "A porcentagem de votos nulos é de", numeroTotalNulosPorcentagem, "%", "A porcentagem de votos nulos é de", numeroTotalvalidosPorcentagem, "%" )
