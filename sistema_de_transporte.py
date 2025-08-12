# Classe base
class Transporte:
    def __init__(self, tipo, velocidade):
        self.tipo = tipo
        self.velocidade = float(velocidade)

# Subclasse Bicicleta
class Bicicleta(Transporte):
    def __init__(self, tipo, velocidade, gear_count):
        super().__init__(tipo, velocidade)
        self.gear_count = int(gear_count)

    def display_info(self):
        print(f"Bicicleta - Tipo: {self.tipo}, Velocidade: {self.velocidade} km/h, Marchas: {self.gear_count}")

# Subclasse Carro
class Carro(Transporte):
    def __init__(self, tipo, velocidade, fuel_type):
        super().__init__(tipo, velocidade)
        self.fuel_type = fuel_type

    def display_info(self):
        print(f"Carro - Tipo: {self.tipo}, Velocidade: {self.velocidade} km/h, Combustível: {self.fuel_type}")

# Teste
bike = Bicicleta("Mountain Bike", 25, 21)
car = Carro("Sedan", 180, "Gasolina")

bike.display_info()
car.display_info()
