#2. Aumento Salarial 📈Objetivo: Ler o salário atual de um funcionário e o percentual de aumento que ele receberá. Calcular e exibir o valor do aumento e o novo salário.

salarioAtual= float(input("Digite o salario original: "))

percentualAumentoSalario= float(input("Digite o percentual da porcentagem que vai ser o aumento: "))

aumentoporcentagem = (salarioAtual *(percentualAumentoSalario/100))

salariofinal = salarioAtual + aumentoporcentagem

print("Seu aumento foi de ", percentualAumentoSalario, "% ", " e o salário final é de ", salariofinal)