class Imovel:
    def __init__(self, tipo, quartos=1, garagem=False, vagas=0, possui_criancas=True):
        self.tipo = tipo.lower()
        self.quartos = quartos
        self.garagem = garagem
        self.vagas = vagas
        self.possui_criancas = possui_criancas
        self.valor_base = self.definir_valor_base()

    def definir_valor_base(self):
        valores = {
            "apartamento": 700,
            "casa": 900,
            "estudio": 1200
        }
        return valores.get(self.tipo, 0)