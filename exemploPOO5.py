class pessoa:
    def __init__(self, nome,idade):
        self.nome = nome
        self.idade = idade
    def saudacao(self):
        print("olá, bem vindo", {self.nome} )
        
pessoa = pessoa("Karina", 20)
pessoa.saudacao()