# Classe Conta
class Conta:
    def __init__(self, holder, balance):
        self.__holder = holder           # atributo privado
        self.__balance = float(balance) # atributo privado

    # Método para depositar
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Depósito de R$ {amount:.2f} realizado com sucesso.")
        else:
            print("O valor do depósito deve ser positivo.")

    # Método para sacar
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Saque de R$ {amount:.2f} realizado com sucesso.")
        else:
            print("Saldo insuficiente para realizar o saque.")

    # Método para ver o saldo
    def ver_saldo(self):
        return self.__balance

# Teste
conta1 = Conta("Henrique", 1000.00)

conta1.deposit(500)
conta1.withdraw(300)
print(f"Saldo atual: R$ {conta1.ver_saldo():.2f}")

conta1.withdraw(1500)  # Teste de saque acima do saldo
