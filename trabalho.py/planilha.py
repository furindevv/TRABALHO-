import csv

class Planilha:
    def gerar_csv(self, aluguel_mensal):
        with open("orcamento_imobiliaria.csv", "w", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["Mês", "Valor (R$)"])
            for i in range(1, 13):
                escritor.writerow([f"Mês {i}", f"{aluguel_mensal:.2f}"])
        print("📁 Arquivo 'orcamento_imobiliaria.csv' gerado com sucesso!\n")