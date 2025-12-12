def soma(*numeros):
    total=0
    for numero in numeros:
        total += numero
    return total
print(soma(1,3,2))
print(soma(10,20,30,40))
print(soma(5))