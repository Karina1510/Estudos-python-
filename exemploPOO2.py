class pessoa:
    def __init__(self, nome, idade): # metodo funcao atribui valor as propriedades do objeto
        self.nome = nome
        self.idade = idade
parametro1= pessoa("Karina", 20)
print("Nome:", parametro1.nome)
print("idade:", parametro1.idade)