class funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = float(salario)

class gerente(funcionario):
    def calcular_bonus(self):
        return self.salario * 0.20
    
class desenvolvedor(funcionario):
    def calcular_bonus(self):
        return self.salario * 0.10
    
#teste


g1 = gerente("Ana", 8000)
d1 = desenvolvedor("Herique", 12000)

print( f"Bonus do gerente {g1.nome}: R$ {g1.calcular_bonus():.2f}" )
print( f"Bonus do desenvolvedor {d1.nome}: R$ {d1.calcular_bonus():.2f}" )      