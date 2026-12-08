from pathlib import Path

from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm

EXTENSOES_IMAGEM = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}
PASTA_ATUAL = Path(__file__).parent


def converter_imagem(origem, formato_destino):
    imagem = Image.open(origem)

    if formato_destino.lower() in ("jpg", "jpeg") and imagem.mode in ("RGBA", "P"):
        imagem = imagem.convert("RGB")

    destino = origem.with_suffix(f".{formato_destino.lower()}")
    imagem.save(destino)
    return destino


def imagem_para_pdf(origem):
    imagem = Image.open(origem)

    if imagem.mode in ("RGBA", "P"):
        imagem = imagem.convert("RGB")

    destino = origem.with_suffix(".pdf")
    imagem.save(destino, "PDF")
    return destino


def texto_para_pdf(origem):
    with open(origem, "r", encoding="utf-8") as f:
        conteudo = f.read()

    destino = origem.with_suffix(".pdf")

    doc = SimpleDocTemplate(
        str(destino),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    estilos = getSampleStyleSheet()
    estilo_normal = estilos["Normal"]

    elementos = []
    for linha in conteudo.split("\n"):
        texto_seguro = linha.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        if texto_seguro.strip() == "":
            texto_seguro = "&nbsp;"
        elementos.append(Paragraph(texto_seguro, estilo_normal))

    doc.build(elementos)
    return destino


def listar_arquivos_convertiveis():
    arquivos = []
    for item in PASTA_ATUAL.rglob("*"):
        if item.is_file() and (item.suffix.lower() in EXTENSOES_IMAGEM or item.suffix.lower() == ".txt"):
            arquivos.append(item)
    return arquivos


def main():
    print("=== CONVERSOR FÁCIL ===\n")

    arquivos = listar_arquivos_convertiveis()

    if not arquivos:
        print("Não achei nenhuma imagem ou .txt nessa pasta (ou subpastas).")
        print("Coloca o arquivo aqui do lado do script e roda de novo.")
        return

    print("Arquivos encontrados:\n")
    for i, arquivo in enumerate(arquivos, 1):
        caminho_relativo = arquivo.relative_to(PASTA_ATUAL)
        print(f"{i} - {caminho_relativo}")

    print()
    escolha = input("Digite o número do arquivo que quer converter: ").strip()

    if not escolha.isdigit() or not (1 <= int(escolha) <= len(arquivos)):
        print("Número inválido.")
        return

    origem = arquivos[int(escolha) - 1]

    print("\nPra qual formato converter?")
    if origem.suffix.lower() == ".txt":
        print("Só é possível converter texto para PDF.")
        destino = texto_para_pdf(origem)
    else:
        print("1 - PDF")
        print("2 - JPG")
        print("3 - PNG")
        print("4 - WEBP")
        opcao = input("Digite a opção: ").strip()

        formatos = {"1": "pdf", "2": "jpg", "3": "png", "4": "webp"}
        formato = formatos.get(opcao)

        if not formato:
            print("Opção inválida.")
            return

        if formato == "pdf":
            destino = imagem_para_pdf(origem)
        else:
            destino = converter_imagem(origem, formato)

    print(f"\nPronto! Arquivo criado: {destino.name}")
    input("\nAperte Enter para fechar...")


if __name__ == "__main__":
    main()