from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from app.models.element import ElementoJSON
from app.engines.builder import SheetBuilderEngine
import os

app = FastAPI()
engine = SheetBuilderEngine()

# Banco de dados temporário para simular a pré-visualização
db_preview = {}

@app.post("/preview")
async def gerar_preview(data: ElementoJSON):
    # Passo 2: Verificação de Integridade (Feita automaticamente pelo Pydantic)
    
    # Passo 3: Tratar os dados (Lógica de Negócio)
    valor_tratado = "Cálculo pendente"
    if data.tipo == "SOMA":
        valor_tratado = 1550.75  # Simulação de um cálculo real no backend
    
    # Passo 4: Adicionar/Atualizar na memória de visualização
    db_preview[data.id] = {
        "valor": valor_tratado,
        "posicao": data.config.posicao,
        "cor": data.config.cor,
        "formato": data.config.formato
    }
    
    # Passo 5: Enviar resposta para o Front
    return {"status": "success", "preview": db_preview[data.id]}

@app.get("/download")
async def baixar_planilha():
    # Caso o botão baixar seja pressionado: gera o arquivo final
    if not db_preview:
        raise HTTPException(status_code=400, detail="Nenhum dado para gerar planilha")
    
    caminho = engine.gerar_arquivo_final(db_preview)
    return FileResponse(path=caminho, filename="planilha_final.xlsx")