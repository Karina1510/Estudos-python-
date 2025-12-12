class pessoa:
    def __init__(self, nome):
        self.nome = nome
    
    def saudacao(self):
        mensagem1 = ("olá", self.nome)
        print(mensagem1)
    def despedida(self):
        mensagem2 = (self.nome)
        print("ate mais", mensagem2)
nomePessoa = pessoa("Karina")

nomePessoa.saudacao()
nomePessoa.despedida()