class carro:
    def __init__(self,nome,cor,placa,chassi,modelo,ano,cambio,tipoCombustivel,quilometragem,fabricanteCarro):
        self.nome = nome
        self.cor = cor
        self.placa = placa
        self.chassi = chassi
        self.modelo = modelo
        self.ano = ano
        self.cambio = cambio
        self.tipoCombustivel = tipoCombustivel
        self.quilometragem = quilometragem
        self.fabricanteCarro = fabricanteCarro
        
veiculo1 = carro(nome= 'Kar', cor='vermelho', placa= '21sdfr', chassi='123445', modelo= 'Mobi', ano= 2012, cambio='manual', tipoCombustivel='flex', quilometragem=1000, fabricanteCarro='fiat' )
        
print("Nome do carro", veiculo1.nome)
print("cor do carro", veiculo1.cor)
print("placa do carro", veiculo1.placa)
print("chassi do carro", veiculo1.chassi)
print("modelo do carro", veiculo1.modelo)
print("ano do carro", veiculo1.ano)
print("cambio do carro", veiculo1.cambio)
print("Tipo combustível do carro", veiculo1.quilometragem)
print("fabricante do carro", veiculo1.fabricanteCarro)