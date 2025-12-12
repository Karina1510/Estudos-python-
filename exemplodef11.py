def carros(carro):
    print("O nome do carro",carro['nome'] )
    print("O modelo do carro",carro['modelo'] ) 
    print("O chassi do carro",carro['chassi'] )   
    print("O marca fabricação do carro",carro['marca'] ) 
    print("O ano combustivél do carro",carro['AnoFabricacao'] )
    print("O tipo combustivél do carro",carro['tipoCombustivel'] ) 
    print("a placa do carro",carro['placaCarro'] ) 

    
classeCarro = {'nome':'karicar','modelo':'mobi','chassi':'abcde','marca': 'fiat','AnoFabricacao': 2019,'tipoCombustivel':'Gasolina','placaCarro':'12dswf'}

carros(classeCarro)