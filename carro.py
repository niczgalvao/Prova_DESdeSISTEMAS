class Carro:
    
    
    def __init__(self, marca, modelo, placa, valor_diaria):
       
        self.marca = marca
        self.modelo = modelo
        self.placa = placa
        self.valor_diaria = valor_diaria
        self.quilometragem = 0
        self.disponivel = True
    
    def exibir(self):
        
        print("carro")
        print(f"Marca:{self.marca}")
        print(f"Modelo:{self.modelo}")
        print(f"Placa:{self.placa}")
        print(f"Valor da Diária:R$ {self.valor_diaria}")
        print(f"Quilometragem:{self.quilometragem} km")
        status = "Disponível" if self.disponivel else "Alugado"
        print(f"Status:{status}")
        print()
    
    def alugar(self):
        
        if self.disponivel:
            self.disponivel = False
            print(f"Carro {self.marca} {self.modelo} alugado com sucesso!")
        else:
            print(f"Erro: O carro {self.marca} {self.modelo} já está alugado!")

    
    def devolver(self, quilometragem_nova):
        
        if self.disponivel:
            print(f"Erro: O carro {self.marca} {self.modelo} não está alugado!")
            return
        
        if quilometragem_nova <= self.quilometragem:
            print(f"Erro: A quilometragem deve ser maior que a atual ({self.quilometragem} km)!")
            print(f"Valor fornecido: {quilometragem_nova} km")
            return
        
        distancia_percorrida = quilometragem_nova - self.quilometragem
        valor_aluguel = (distancia_percorrida / 100) * self.valor_diaria
        
        self.quilometragem = quilometragem_nova
        self.disponivel = True
        
        print(f"Carro devolvido com sucesso!")
        print(f"Distância percorrida: {distancia_percorrida} km")
        print(f"Valor do aluguel: R$ {valor_aluguel}")