from fastapi import FastAPI, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from docxtpl import DocxTemplate
from docx2pdf import convert
import uuid
import os

app = FastAPI()

PASTA_DOCX = "docx"
PASTA_PDF = "pdf"

os.makedirs(PASTA_DOCX, exist_ok=True)
os.makedirs(PASTA_PDF, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.post("/gerar")
def gerar(nome: str = Form(...)):

    doc = DocxTemplate("template.docx")

    dados = {
        "nome": nome
    }

    doc.render(dados)

    file_id = str(uuid.uuid4())

    caminho_docx = f"{PASTA_DOCX}/curriculo_{file_id}.docx"
    caminho_pdf = f"{PASTA_PDF}/curriculo_{file_id}.pdf"

    doc.save(caminho_docx)

    convert(caminho_docx, caminho_pdf)

    return FileResponse(
        caminho_pdf,
        media_type="application/pdf"
    )