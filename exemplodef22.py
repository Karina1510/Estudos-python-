def pessoa(**minhavar):
    print("Tipo:", type(minhavar))
    print("nome:", minhavar["nome"])
    print("Idade:", minhavar["idade"])
    print("Todos os dados:", minhavar)
pessoa(nome = 'karina', idade= 20, cidade="sao paulo")