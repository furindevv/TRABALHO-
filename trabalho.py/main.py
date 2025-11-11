from imobiliaria import Imobiliaria
from imovel import Imovel

# -------------------------------
# Execução Principal
# -------------------------------
if __name__ == "__main__":
    print("=== SISTEMA DE ORÇAMENTO RM IMOBILIÁRIA ===\n")

    tipo = input("Digite o tipo de imóvel (apartamento / casa / estudio): ").lower()
    quartos = int(input("Quantidade de quartos (1 ou 2): "))
    garagem = input("Deseja garagem? (s/n): ").lower() == "s"
    vagas = 0
    if tipo == "estudio":
        vagas = int(input("Quantas vagas de estacionamento deseja? "))
    possui_criancas = input("Possui crianças? (s/n): ").lower() == "s"

    # Criação dos objetos
    imovel = Imovel(tipo, quartos, garagem, vagas, possui_criancas)
    imobiliaria = Imobiliaria("RM Imobiliária")

    # Geração do orçamento
    imobiliaria.gerar_orcamento(imovel)
