# Classe base
class Pessoa:
    def __init__(self, name, age):
        self.name = name
        self.age = int(age)

# Subclasse Professor
class Professor(Pessoa):
    def __init__(self, name, age, assunto):
        super().__init__(name, age)
        self.assunto = assunto

    def teach(self):
        print(f"O professor {self.name}, de {self.age} anos, está ensinando {self.assunto}.")

# Subclasse Aluno
class Aluno(Pessoa):
    def __init__(self, name, age, nota):
        super().__init__(name, age)
        self.nota = int(nota)

    def study(self):
        print(f"O aluno {self.name}, de {self.age} anos, está estudando. Nota atual: {self.nota}.")

# Teste
prof = Professor("Carlos", 45, "Matemática")
aluno = Aluno("João", 16, 8)

prof.teach()
aluno.study()
