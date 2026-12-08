import re
import json
import os
from pathlib import Path
from datetime import datetime

import requests
from plyer import notification

URL_PRODUTO = "https://www.pichau.com.br/memoria-kingston-fury-beast-16gb-1x16gb-ddr4-3200mhz-c16-preto-kf432c16bb1-16"
ARQUIVO_HISTORICO = Path(__file__).parent / "historico_precos.json"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
    "Referer": "https://www.google.com/",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}


def pegar_preco_atual():
    resposta = requests.get(URL_PRODUTO, headers=HEADERS, timeout=15)
    resposta.raise_for_status()

    # o preço vem numa meta tag: meta-product:price:amount ou property="product:price:amount"
    match = re.search(r'product:price:amount["\']?\s*content=["\']([\d.,]+)', resposta.text)
    if not match:
        match = re.search(r'"price"\s*:\s*"?([\d.]+)"?', resposta.text)

    if not match:
        raise ValueError("Não consegui achar o preço na página. O site pode ter mudado a estrutura.")

    preco_texto = match.group(1).replace(",", "")
    return float(preco_texto)


def carregar_historico():
    if ARQUIVO_HISTORICO.exists():
        with open(ARQUIVO_HISTORICO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"menor_preco_visto": None, "registros": []}


def salvar_historico(dados):
    with open(ARQUIVO_HISTORICO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)


def notificar(titulo, mensagem):
    try:
        notification.notify(title=titulo, message=mensagem, timeout=10)
    except Exception as e:
        print(f"(Não consegui mandar notificação: {e})")


def main():
    print("Verificando preço...")
    preco_atual = pegar_preco_atual()
    print(f"Preço atual: R$ {preco_atual:.2f}")

    dados = carregar_historico()
    menor_anterior = dados["menor_preco_visto"]

    dados["registros"].append({
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "preco": preco_atual,
    })

    if menor_anterior is None:
        dados["menor_preco_visto"] = preco_atual
        salvar_historico(dados)
        print("Primeira verificação, preço registrado como referência.")
        return

    if preco_atual < menor_anterior:
        diferenca = menor_anterior - preco_atual
        print(f"Preço caiu! De R$ {menor_anterior:.2f} para R$ {preco_atual:.2f} (-R$ {diferenca:.2f})")
        notificar(
            "Preço da RAM caiu!",
            f"Kingston Fury Beast 16GB agora R$ {preco_atual:.2f} (economia de R$ {diferenca:.2f})",
        )
        dados["menor_preco_visto"] = preco_atual
    else:
        print(f"Sem queda. Menor preço registrado continua sendo R$ {menor_anterior:.2f}")

    salvar_historico(dados)


if __name__ == "__main__":
    main()