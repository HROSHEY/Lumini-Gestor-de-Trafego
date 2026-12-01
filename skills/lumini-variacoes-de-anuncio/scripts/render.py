#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lumini: renderiza um modelo HTML em PNG nas dimensões exatas, usando o Chrome,
Chromium ou Edge que já estiver instalado. Só biblioteca padrão do Python.

Os modelos usam marcadores {{CHAVE}} ou {{CHAVE|valor padrão}}. Você preenche com --var.
Automáticos: LARGURA, ALTURA, FORMATO (classe css) e IMAGEM_CSS (a partir de --var IMAGEM=caminho).

Exemplos:
  python3 -I render.py --html ../assets/criativo.html --formato 4x5 --saida arte.png \\
      --var TITULO="Seu título aqui" --var CTA="Saiba mais" --var IMAGEM=base.png
  python3 -I render.py --html banner.html --dimensoes 1200x360 --saida banner.png --escala 2
"""
import argparse
import glob
import html
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

FORMATOS = {
    "1x1": (1080, 1080, "f-1x1"),
    "4x5": (1080, 1350, "f-4x5"),
    "4x5-alta": (1086, 1448, "f-4x5"),
    "9x16": (1080, 1920, "f-9x16"),
    "banner-checkout": (1200, 360, "f-banner"),
}
MARCADOR = re.compile(r"\{\{\s*([A-Z0-9_]+)\s*(?:\|(.*?))?\}\}", re.S)


def eh_shell(caminho):
    return "headless-shell" in os.path.basename(caminho).lower()


def achar_navegador():
    """Prefere o chrome-headless-shell do Playwright (o mais confiável, sobretudo em servidores).
    Depois tenta Chrome, Chromium e Edge instalados."""
    if os.environ.get("CHROME_PATH") and os.path.exists(os.environ["CHROME_PATH"]):
        return os.environ["CHROME_PATH"]
    casa = str(pathlib.Path.home())
    bases = [os.environ.get("PLAYWRIGHT_BROWSERS_PATH", ""), casa + "/.cache/ms-playwright", "/var/lib/*/.cache/ms-playwright",
             casa + "/AppData/Local/ms-playwright", casa + "/Library/Caches/ms-playwright"]
    for base in [b for b in bases if b]:
        for padrao in ("chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell*",):
            achados = [p for p in sorted(glob.glob(base + "/" + padrao)) if os.path.isfile(p) and not p.endswith((".so", ".pak"))]
            if achados:
                return achados[-1]
    for nome in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome", "msedge", "microsoft-edge"):
        achado = shutil.which(nome)
        if achado:
            return achado
    padroes = []
    for base in [b for b in bases if b]:
        padroes += [base + "/chromium-*/chrome-linux*/chrome", base + "/chromium-*/chrome-win*/chrome.exe",
                    base + "/chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium"]
    padroes += [
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
        "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for padrao in padroes:
        achados = sorted(glob.glob(padrao))
        if achados:
            return achados[-1]
    return None


def tamanho_png(caminho):
    with open(caminho, "rb") as f:
        cab = f.read(24)
    if cab[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(cab[16:20], "big"), int.from_bytes(cab[20:24], "big")


def preencher(texto, valores, automaticos):
    faltando = []

    def troca(m):
        chave, padrao = m.group(1), m.group(2)
        if chave in automaticos:
            return automaticos[chave]
        if chave in valores:
            return html.escape(valores[chave], quote=True)
        if padrao is not None:
            return padrao
        faltando.append(chave)
        return ""

    resultado = MARCADOR.sub(troca, texto)
    return resultado, sorted(set(faltando))


def parse_args():
    p = argparse.ArgumentParser(description="Renderiza HTML em PNG nas dimensões exatas.")
    p.add_argument("--html", required=True, help="modelo HTML")
    p.add_argument("--saida", required=True, help="arquivo PNG de saída")
    p.add_argument("--formato", choices=sorted(FORMATOS), help="formato pronto")
    p.add_argument("--dimensoes", help="LxA em pixels, ex.: 1200x360")
    p.add_argument("--escala", type=float, default=1.0, help="fator de escala (2 = o dobro de pixels)")
    p.add_argument("--var", action="append", default=[], metavar="CHAVE=valor", help="preenche um marcador")
    args = p.parse_args()
    if not args.formato and not args.dimensoes:
        p.error("informe --formato ou --dimensoes")
    return args


def principal():
    args = parse_args()
    if args.formato:
        largura, altura, classe = FORMATOS[args.formato]
    else:
        m = re.fullmatch(r"(\d{2,5})x(\d{2,5})", args.dimensoes)
        if not m:
            sys.exit("ERRO: use --dimensoes no formato LxA, por exemplo 1200x360")
        largura, altura, classe = int(m.group(1)), int(m.group(2)), "f-livre"
    valores = {}
    for item in args.var:
        if "=" not in item:
            sys.exit("ERRO: --var precisa ser CHAVE=valor (recebi: %s)" % item)
        chave, valor = item.split("=", 1)
        valores[chave.strip().upper()] = valor
    imagem = valores.get("IMAGEM", "")
    if imagem and os.path.isfile(imagem):
        imagem_css = "url('%s')" % pathlib.Path(imagem).resolve().as_uri()
    else:
        if imagem:
            sys.exit("ERRO: a imagem informada não existe: %s" % imagem)
        imagem_css = "none"
    automaticos = {"LARGURA": str(largura), "ALTURA": str(altura), "FORMATO": classe, "IMAGEM_CSS": imagem_css}

    origem = pathlib.Path(args.html).resolve()
    if not origem.is_file():
        sys.exit("ERRO: modelo HTML não encontrado: %s" % origem)
    conteudo, faltando = preencher(origem.read_text(encoding="utf-8"), valores, automaticos)
    if faltando:
        sys.exit("ERRO: faltam valores para: %s (use --var CHAVE=valor)" % ", ".join(faltando))

    navegador = achar_navegador()
    if not navegador:
        sys.exit("ERRO: não achei Chrome, Chromium nem Edge. Instale um deles ou defina CHROME_PATH.")

    saida = pathlib.Path(args.saida).resolve()
    saida.parent.mkdir(parents=True, exist_ok=True)
    temporario = origem.parent / (".lumini-render-%d.html" % os.getpid())
    perfil = tempfile.mkdtemp(prefix="lumini-perfil-")
    try:
        temporario.write_text(conteudo, encoding="utf-8")
        comando = [
            navegador, "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--no-default-browser-check",
            "--disable-extensions", "--allow-file-access-from-files", "--user-data-dir=" + perfil,
            "--force-device-scale-factor=%s" % args.escala, "--window-size=%d,%d" % (largura, altura),
            "--virtual-time-budget=4000", "--screenshot=" + str(saida), temporario.as_uri(),
        ]
        if not eh_shell(navegador):
            comando.insert(1, "--headless=new")
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            comando.insert(1, "--no-sandbox")
        if saida.exists():
            saida.unlink()
        try:
            subprocess.run(comando, check=False, timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        except subprocess.TimeoutExpired:
            sys.exit("ERRO: o navegador demorou demais para renderizar. Em servidores Linux, instale o Chromium do Playwright (npx playwright install chromium), que inclui o chrome-headless-shell, ou defina CHROME_PATH.")
    finally:
        try:
            temporario.unlink()
        except OSError:
            pass
        shutil.rmtree(perfil, ignore_errors=True)

    if not saida.is_file():
        sys.exit("ERRO: o navegador não gerou o arquivo %s" % saida)
    esperado = (int(round(largura * args.escala)), int(round(altura * args.escala)))
    real = tamanho_png(saida)
    print("%s | %s | %d KB" % (saida, "%dx%d" % real if real else "tamanho desconhecido", saida.stat().st_size // 1024))
    if real != esperado:
        sys.exit("AVISO: dimensões diferentes do esperado (%dx%d). Confira a imagem antes de entregar." % esperado)


if __name__ == "__main__":
    principal()
