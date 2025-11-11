from imovel import Imovel
from planilha import Planilha

class Imobiliaria:
    def __init__(self, nome):
        self.nome = nome
        self.valor_contrato = 2000
        self.max_parcelas = 5

    def calcular_aluguel(self, imovel: Imovel):
        total = imovel.valor_base

        # Aumentos por quartos
        if imovel.tipo == "apartamento" and imovel.quartos == 2:
            total += 200
        elif imovel.tipo == "casa" and imovel.quartos == 2:
            total += 250

        # Garagem / vagas
        if imovel.tipo in ["apartamento", "casa"] and imovel.garagem:
            total += 300
        elif imovel.tipo == "estudio":
            if imovel.vagas >= 2:
                total += 250 + (imovel.vagas - 2) * 60

        # Desconto se não possui crianças (somente apartamento)
        if imovel.tipo == "apartamento" and not imovel.possui_criancas:
            total *= 0.95

        return total

    def calcular_parcelas(self):
        return self.valor_contrato / self.max_parcelas

    def gerar_orcamento(self, imovel: Imovel):
        aluguel_mensal = self.calcular_aluguel(imovel)
        parcela_contrato = self.calcular_parcelas()
        total_primeira_parcela = aluguel_mensal + parcela_contrato

        # Exibição
        print(f"\n🏢 {self.nome} - ORÇAMENTO DE ALUGUEL 🏢")
        print(f"Tipo de imóvel: {imovel.tipo.capitalize()}")
        print(f"Quartos: {imovel.quartos}")
        print(f"Garagem: {'Sim' if imovel.garagem else 'Não'}")
        if imovel.tipo == "estudio":
            print(f"Vagas de estacionamento: {imovel.vagas}")
        print(f"Possui crianças: {'Sim' if imovel.possui_criancas else 'Não'}")
        print("-" * 40)
        print(f"Valor mensal do aluguel: R${aluguel_mensal:.2f}")
        print(f"Contrato: R${self.valor_contrato:.2f} (em até {self.max_parcelas}x de R${parcela_contrato:.2f})")
        print(f"Primeira parcela total: R${total_primeira_parcela:.2f}")
        print("-" * 40)

        # Cria planilha com parcelas
        planilha = Planilha()
        planilha.gerar_csv(aluguel_mensal)
