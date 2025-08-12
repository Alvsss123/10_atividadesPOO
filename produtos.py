# Classe base
class Produto:
    def __init__(self, name, price, em_estoque):
        self.name = name
        self.price = float(price)
        self.__em_estoque = int(em_estoque)  # atributo privado

    # Método para verificar o estoque
    def verificar_estoque(self):
        return self.__em_estoque

    # Método para vender um produto
    def vender(self):
        if self.__em_estoque > 0:
            self.__em_estoque -= 1
            print(f"{self.name} vendido com sucesso.")
        else:
            print(f"{self.name} está fora de estoque.")

    # Método para aplicar desconto
    def aplicar_desconto(self, percentual):
        desconto = self.price * (percentual / 100)
        self.price -= desconto
        print(f"Novo preço de {self.name}: R$ {self.price:.2f}")

# Subclasse Eletrônico
class Eletronico(Produto):
    def __init__(self, name, price, em_estoque, voltagem):
        super().__init__(name, price, em_estoque)
        self.voltagem = voltagem
# Subclasse Comida
class Comida(Produto):
    def __init__(self, name, price, em_estoque, validade):
        super().__init__(name, price, em_estoque)
        self.validade = validade

# Teste
tv = Eletronico("Smart TV", 2500.00, 5, "220V")
banana = Comida("Banana", 3.50, 10, "12/08/2025")

# Testando métodos
tv.vender()
tv.aplicar_desconto(10)
print(f"Estoque restante da TV: {tv.verificar_estoque()}")

banana.vender()
banana.aplicar_desconto(5)
print(f"Estoque restante da Banana: {banana.verificar_estoque()}")
