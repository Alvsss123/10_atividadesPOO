class animal:
    def __init__(self, nome, som):
        self.nome = nome
        self.som = som

    def fazer_som(self):
        print(f"{self.nome} faz {self.som}") 
        """ Isto eu ultilizo para dar as funcoes para os animais"""

class cachorro(animal):
    def __init__(self, nome):
        super().__init__(nome, "Au Au Au") 
    def fazer_som(self):
        print(f"{self.nome} diz: Au Au Au")


class gato(animal):
    def __init__(self, nome):
        super().__init__(nome, "Meow")
    def fazer_som(self):
        print(f"{self.nome} diz: Meow")
    
    """ Acima eu defini as classes "filhas" que sao cachorro e gato"""

#test
    
dog = cachorro("Teo")
cat = gato("Chaninho")

dog.fazer_som()
cat.fazer_som()
    