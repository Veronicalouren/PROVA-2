class Computador:
    def __init__(self, patrimonio, sistema):
        self.patrimonio = patrimonio
        self.sistema = sistema 

class Laboratorio:
    def __init__(self, nome):
        self.nome = nome 
        self.computadores = []
    
    def adicionar_computador(self, patrimonio, sistema):
        computador = Computador(patrimonio, sistema)
        self.computadores.append(computador)
    
    def total(self):
        return(len(self.computadores))
    
    def relatorio(self):
            if len(self.computadores) != 0:
                for computador in self.computadores:
                    print(f"Patrimônio: {computador.patrimonio}")
                    print(f"Sistema: {computador.sistema}")
            else:
                 print("Nenhum computador cadastrado.")

#Programa principal

laboratorio = Laboratorio("Lab. A106")

laboratorio.relatorio()

laboratorio.adicionar_computador("P12345", "Linux")
laboratorio.adicionar_computador("V54321", "Windows")
laboratorio.adicionar_computador("S12345", "Fedora")

print(laboratorio.total())

laboratorio.relatorio()






    


