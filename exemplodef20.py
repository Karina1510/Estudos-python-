def contagem(*numeros):
    if len(numeros) == 0:
        return None
    max_numero = numeros[0]
    for numero in numeros:
        if numero > max_numero:
            max_numero = numero
        return max_numero
print(contagem(3,2,4,5,11,45))