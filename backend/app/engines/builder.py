from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

class SheetBuilderEngine:
    def gerar_arquivo_final(self, dados_memoria):
        wb = Workbook()
        ws = wb.active
        
        for item_id, info in dados_memoria.items():
            celula = ws[info['posicao']]
            celula.value = info['valor']
            
            # Tratamento de cores (Remove o # para o openpyxl)
            cor_limpa = info['cor'].replace("#", "")
            celula.fill = PatternFill(start_color=cor_limpa, end_color=cor_limpa, fill_type="solid")
            
            # Tratamento de Formato
            if "Moeda" in info['formato']:
                celula.number_format = 'R$ #,##0.00'

        nome_arq = "output.xlsx"
        wb.save(nome_arq)
        return nome_arq