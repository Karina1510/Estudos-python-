class pessoa:
    def __init__(self, nome, idade=18):
        self.nome = nome
        self.idade = idade
pessoa1 = pessoa('Karina Silva')
pessoa2 = pessoa('Julia souza', 12)

print("Nome:", pessoa1.nome,)
print("Idade:", pessoa2.idade)
        