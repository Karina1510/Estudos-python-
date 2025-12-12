class pessoa:
    def __init__(self, nome):
        self.nome = nome
    def mostrarNome(self):
        print("Nome", self.nome)
        
eu = pessoa("Karina")

eu.mostrarNome()