class Produto:
    def __init__(self, quantidade: int, preco: float):
        self.__quantidade = quantidade
        self.__preco = preco

    # Métodos para consultar os valores
    def consultar_quantidade(self):
        return self.__quantidade

    def consultar_preco(self):
        return self.__preco

    # Métodos para alterar os valores com validação
    def alterar_quantidade(self, nova_quantidade: int):
        if nova_quantidade >= 0:
            self.__quantidade = nova_quantidade
        else:
            raise ValueError("A quantidade não pode ser negativa.")

    def alterar_preco(self, novo_preco: float):
        if novo_preco >= 0:
            self.__preco = novo_preco
        else:
            raise ValueError("O preço não pode ser negativo.")

# ============================
# Teste da classe Produto
# ============================

# Criando uma instância de Produto
produto = Produto(10, 29.99)

# Consultando os valores iniciais
print("Quantidade inicial:", produto.consultar_quantidade())
print("Preço inicial:", produto.consultar_preco())

# Alterando os valores
produto.alterar_quantidade(20)
produto.alterar_preco(34.50)

# Consultando os valores atualizados
print("Quantidade atualizada:", produto.consultar_quantidade())
print("Preço atualizado:", produto.consultar_preco())

# Testando validações
try:
    produto.alterar_quantidade(-5)
except ValueError as e:
    print("Erro ao alterar quantidade:", e)

try:
    produto.alterar_preco(-10.0)
except ValueError as e:
    print("Erro ao alterar preço:", e)
