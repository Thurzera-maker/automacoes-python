import os
import shutil
from pathlib import Path

PASTA_DOWNLOADS = Path.home() / "Downloads"

CATEGORIAS = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Instaladores": [".exe", ".msi"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audios": [".mp3", ".wav", ".flac"],
    "Codigo": [".py", ".js", ".html", ".css", ".json", ".java", ".c", ".cpp"],
}


def categoria_do_arquivo(extensao):
    for categoria, extensoes in CATEGORIAS.items():
        if extensao.lower() in extensoes:
            return categoria
    return "Outros"


def organizar():
    if not PASTA_DOWNLOADS.exists():
        print(f"Pasta não encontrada: {PASTA_DOWNLOADS}")
        return

    movidos = 0

    for item in PASTA_DOWNLOADS.iterdir():
        if item.is_dir():
            continue  # não mexe em pastas já existentes

        categoria = categoria_do_arquivo(item.suffix)
        pasta_destino = PASTA_DOWNLOADS / categoria
        pasta_destino.mkdir(exist_ok=True)

        destino = pasta_destino / item.name

        # evita sobrescrever arquivo com mesmo nome
        contador = 1
        while destino.exists():
            destino = pasta_destino / f"{item.stem}_{contador}{item.suffix}"
            contador += 1

        shutil.move(str(item), str(destino))
        movidos += 1
        print(f"Movido: {item.name} -> {categoria}/")

    print(f"\nConcluído! {movidos} arquivo(s) organizado(s).")


if __name__ == "__main__":
    organizar()