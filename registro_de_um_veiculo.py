class veiculo:
    def __init__(self, make, model):
        self.make = make
        self.model = model

class carro(veiculo):
    def __init__(self, make, model, portas):
        super().__init__(make, model)
        self.portas = int(portas)
    def exibir_detalhes(self):
        print(f"Carro - Marca: {self.make}, Modelo: {self.model}, portas: {self.portas}.")


class motos(veiculo):
    def __init__(self, make, model, deslocamento):
        super().__init__(make, model)
        self.deslocamento = float (deslocamento)

    def exibir_detalhes(self):
        print(f"Motocicleta - Marca: {self.make},  Modelo: {self.model}, Deslocamento: {self.deslocamento}cc")

#teste
carro1 = carro("Toyota", "Corola", 4 )
moto1 = motos("Honda", "Titan 160", 650)


carro1.exibir_detalhes()
moto1.exibir_detalhes()