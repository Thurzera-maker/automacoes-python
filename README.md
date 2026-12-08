# Automações em Python

Scripts que uso no dia a dia para tarefas repetitivas no Windows.

## Scripts

### `organizador_downloads.py`
Organiza a pasta Downloads movendo cada arquivo para uma subpasta pela extensão
(Imagens, Documentos, Compactados, Instaladores, Vídeos, Áudios, Código, Outros).
Não sobrescreve arquivos com o mesmo nome. Roda sozinho por uma tarefa agendada do Windows.

### `conversor_de_arquivos.py`
Lista as imagens e arquivos `.txt` da pasta e converte o escolhido:
imagem para PDF, JPG, PNG ou WEBP (tratando transparência) e texto para PDF em A4.
Usa **Pillow** e **ReportLab**.

### `monitor_de_preco.py`
Busca o preço de um produto em uma loja online com **requests**, extrai o valor do HTML
com expressões regulares, guarda o histórico em JSON e envia uma notificação do Windows
(**plyer**) quando o preço cai abaixo do menor já registrado. Troque `URL_PRODUTO` pelo produto que quiser acompanhar.

## Tecnologias
Python 3, Pillow, ReportLab, requests, plyer, pathlib, shutil, re.

## Como rodar
```
pip install -r requirements.txt
python organizador_downloads.py
python conversor_de_arquivos.py
python monitor_de_preco.py
```
