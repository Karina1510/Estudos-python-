class carro:
    def __init__(self, cor,marca,modelo):
        self.cor = cor
        self.marca = marca
        self.modelo = modelo
    def mostrarInformacoes(self):
        print("Cor do carro:", self.cor )
        print("Modelo do carro:", self.modelo)
        print("Marca do carro", self.marca)

carro1 = carro("vermelho","fiat","argo")

carro1.mostrarInformacoes()