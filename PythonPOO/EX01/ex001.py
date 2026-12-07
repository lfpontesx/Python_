#declaração de Classes
class Garfanhoto:
    def __init__(self, n='vazio', idade=0):  #Metodo construtor
        #Atributos de instancia
        self.nome = n
        self.idade = idade

    #Metodos de instancia
    def aniversario(self):
        self.idade += 1

    def mensagem(self):
        return f"{self.nome} é Garfanhato e tem {self.idade} anos"

# Declaração de objetos
g1 = Garfanhoto("Marcos", 25)
g1.aniversario()
print(g1.mensagem())

g2 = Garfanhoto()
g2.aniversario()
print(g2.mensagem())