# Classe base
class Roupas:
    def __init__(self, size, color):
        self.size = size
        self.color = color

# Subclasse Camisa
class Camisa(Roupas):
    def __init__(self, size, color, sleeve_length):
        super().__init__(size, color)
        self.sleeve_length = sleeve_length

    def display_details(self):
        print(f"Camisa - Tamanho: {self.size}, Cor: {self.color}, Comprimento da manga: {self.sleeve_length}")

# Subclasse Calça
class Calca(Roupas):
    def __init__(self, size, color, waist_size):
        super().__init__(size, color)
        self.waist_size = waist_size

    def display_details(self):
        print(f"Calça - Tamanho: {self.size}, Cor: {self.color}, Cintura: {self.waist_size}")

# Teste
camisa1 = Camisa("M", "Azul", "Longa")
calca1 = Calca("G", "Preta", 42)

camisa1.display_details()
calca1.display_details()
