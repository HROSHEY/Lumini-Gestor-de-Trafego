#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Testes dos scripts do Lumini. Não precisa de internet nem de token real.

Uso:  python3 testes/testar.py
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import servidor_falso as falso  # noqa: E402

INSIGHTS = RAIZ / "skills" / "lumini-metricas-meta-ads" / "scripts" / "insights.py"
RENDER = RAIZ / "skills" / "lumini-variacoes-de-anuncio" / "scripts" / "render.py"
PREPARAR = RAIZ / "skills" / "lumini-publicacao-de-anuncios" / "scripts" / "preparar.py"
CRIATIVO = RAIZ / "skills" / "lumini-variacoes-de-anuncio" / "assets" / "criativo.html"
BANNER = RAIZ / "skills" / "lumini-traducao-de-banners" / "assets" / "banner-checkout.html"

falhas = 0
puladas = 0


def verifica(condicao, nome, detalhe=""):
    global falhas
    print("%s %s %s" % ("OK   " if condicao else "FALHA", nome, "" if condicao else detalhe))
    if not condicao:
        falhas += 1


def rodar(script, argumentos, ambiente=None):
    env = dict(os.environ)
    env.update({"LUMINI_ESPERA_BASE": "0.01"})
    env.update(ambiente or {})
    return subprocess.run([sys.executable, "-I", str(script)] + argumentos, capture_output=True, text=True, env=env, timeout=120)


def testar_insights(base):
    ambiente = {"META_SYSTEM_USER_TOKEN": falso.TOKEN_DE_TESTE}
    r = rodar(INSIGHTS, ["--conta", "111", "--periodo", "yesterday", "--nivel", "ad", "--base-url", base, "--json"], ambiente)
    verifica(r.returncode == 0, "insights roda sem erro", r.stderr)
    dados = json.loads(r.stdout) if r.returncode == 0 else {"linhas": [], "total": {}, "meta": {}}
    verifica(len(dados["linhas"]) == 3, "lê as 2 páginas (3 anúncios)", len(dados["linhas"]))
    verifica(dados["total"].get("gasto") == 100.0, "soma o gasto total (R$ 100)", dados["total"].get("gasto"))
    verifica(dados["total"].get("vendas_meta") == 6, "não conta a compra em dobro ou triplo (6)", dados["total"].get("vendas_meta"))
    verifica(dados["meta"].get("tipo_de_compra_usado") == "omni_purchase", "escolhe um só tipo de compra")
    verifica(dados["total"].get("custo_por_venda") == 16.67, "custo por venda do total", dados["total"].get("custo_por_venda"))
    verifica(dados["linhas"][0]["item"] == "AD01_IMG_A", "ordena pelo maior gasto")
    verifica(dados["linhas"][-1]["custo_por_venda"] is None, "anúncio sem venda fica sem custo por venda")
    verifica(any("mais de um tipo de compra" in a for a in dados.get("avisos", [])), "avisa sobre tipos de compra repetidos")

    log = json.loads(urllib.request.urlopen(base + "/__log").read().decode())
    gets = [l for l in log if l["metodo"] == "GET" and "/insights" in l["caminho"]]
    verifica(all("access_token" not in l["caminho"] for l in gets), "o token nunca vai na URL (nem na página 2)")
    verifica(all(l["auth"] == "Bearer " + falso.TOKEN_DE_TESTE for l in gets), "o token vai no cabeçalho Authorization")
    verifica(all(l["metodo"] == "GET" for l in log if l["caminho"] != "/__log"), "só faz GET (somente leitura)")

    r = rodar(INSIGHTS, ["--conta", "act_111", "--nivel", "campaign", "--base-url", base], ambiente)
    verifica(r.returncode == 0 and "| **TOTAL** |" in r.stdout and "R$ 100,00" in r.stdout, "tabela em reais, com total", r.stdout[-300:])
    verifica("Fonte: Meta Ads" in r.stdout, "a tabela lembra de confirmar na plataforma de vendas")

    r = rodar(INSIGHTS, ["--conta", "222", "--base-url", base, "--json"], ambiente)
    verifica(r.returncode == 0, "tenta de novo depois do limite de uso (código 17)", r.stderr)

    r = rodar(INSIGHTS, ["--conta", "333", "--base-url", base], ambiente)
    verifica(r.returncode == 1 and "token é inválido" in r.stderr, "erro 190 explica o que fazer", r.stderr)
    verifica(falso.TOKEN_DE_TESTE not in r.stdout + r.stderr, "o token não aparece na mensagem de erro")

    r = rodar(INSIGHTS, ["--conta", "111", "--base-url", base], {"META_SYSTEM_USER_TOKEN": "", "META_SYSTEM_USER_TOKEN_FILE": ""})
    verifica(r.returncode == 1 and "Token não encontrado" in r.stderr, "sem token, avisa de forma clara")

    r = rodar(INSIGHTS, ["--conta", "111", "--base-url", base, "--desde", "2026-11-27"], ambiente)
    verifica(r.returncode != 0, "recusa --desde sem --ate")

    arquivo = pathlib.Path(tempfile.mkdtemp()) / "token.txt"
    arquivo.write_text(falso.TOKEN_DE_TESTE + "\n", encoding="utf-8")
    r = rodar(INSIGHTS, ["--conta", "111", "--base-url", base, "--json"], {"META_SYSTEM_USER_TOKEN": "", "META_SYSTEM_USER_TOKEN_FILE": str(arquivo)})
    verifica(r.returncode == 0, "aceita o token por arquivo (META_SYSTEM_USER_TOKEN_FILE)", r.stderr)


def tamanho_png(caminho):
    cab = open(caminho, "rb").read(24)
    return int.from_bytes(cab[16:20], "big"), int.from_bytes(cab[20:24], "big")


def testar_render():
    global puladas
    sys.path.insert(0, str(RENDER.parent))
    import importlib
    render = importlib.import_module("render")
    if not render.achar_navegador():
        puladas += 1
        print("PULADO render: não achei Chrome, Chromium nem Edge neste computador")
        return
    pasta = pathlib.Path(tempfile.mkdtemp())
    casos = [
        (CRIATIVO, ["--formato", "1x1"], (1080, 1080)),
        (CRIATIVO, ["--formato", "4x5"], (1080, 1350)),
        (CRIATIVO, ["--formato", "9x16"], (1080, 1920)),
        (BANNER, ["--dimensoes", "1200x360"], (1200, 360)),
        (BANNER, ["--dimensoes", "1200x360", "--escala", "2"], (2400, 720)),
    ]
    for i, (modelo, extra, esperado) in enumerate(casos):
        saida = pasta / ("saida%d.png" % i)
        r = rodar(RENDER, ["--html", str(modelo), "--saida", str(saida), "--var", "TITULO=Teste de <título> & acentuação ção", "--var", "SUBTITULO=Subtítulo de teste", "--var", "ITEM_1=Item um"] + extra)
        ok = r.returncode == 0 and saida.is_file() and tamanho_png(saida) == esperado
        verifica(ok, "render %s %s = %dx%d" % (modelo.name, " ".join(extra), esperado[0], esperado[1]), (r.stderr + r.stdout)[-300:])
    r = rodar(RENDER, ["--html", str(CRIATIVO), "--formato", "1x1", "--saida", str(pasta / "x.png")])
    verifica(r.returncode != 0 and "TITULO" in (r.stderr + r.stdout), "recusa renderizar sem o título (marcador obrigatório)")
    arq = pathlib.Path(CRIATIVO).parent
    verifica(not list(arq.glob(".lumini-render-*.html")), "não deixa arquivo temporário para trás")
    r = rodar(RENDER, ["--html", str(CRIATIVO), "--formato", "1x1", "--saida", str(pasta / "y.png"), "--var", "TITULO=a", "--var", "IMAGEM=/nao/existe.png"])
    verifica(r.returncode != 0, "recusa imagem que não existe")


def png_falso(caminho, largura, altura):
    """PNG mínimo: o script só lê o cabeçalho (assinatura e IHDR)."""
    assinatura = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    cab = assinatura + (13).to_bytes(4, "big") + b"IHDR" + largura.to_bytes(4, "big") + altura.to_bytes(4, "big") + bytes([8, 2, 0, 0, 0]) + bytes(4)
    pathlib.Path(caminho).write_bytes(cab)


def jpeg_falso(caminho, largura, altura):
    sof = bytes([0xFF, 0xC0]) + (17).to_bytes(2, "big") + bytes([8]) + altura.to_bytes(2, "big") + largura.to_bytes(2, "big") + bytes([3, 1, 0x11, 0, 2, 0x11, 1, 3, 0x11, 1])
    pathlib.Path(caminho).write_bytes(bytes([0xFF, 0xD8]) + sof + bytes([0xFF, 0xD9]))


def testar_preparar(base):
    pasta = pathlib.Path(tempfile.mkdtemp())
    p4x5, p1x1, j4x5 = pasta / "a.png", pasta / "b.png", pasta / "c.jpg"
    png_falso(p4x5, 1080, 1350)
    png_falso(p1x1, 1080, 1080)
    jpeg_falso(j4x5, 1080, 1350)
    ok_url = base + "/destino/ok"

    r = rodar(PREPARAR, ["--imagem", str(p4x5), "--formato", "4x5", "--url", ok_url, "--campanha", "BR_VENDAS_X", "--anuncio", "AD01_IMG_A"])
    dados = json.loads(r.stdout) if r.stdout.strip() else {}
    verifica(r.returncode == 0 and dados.get("ok") is True, "preparar: anúncio certo passa (código 0)", r.stderr + r.stdout[-200:])
    url = dados.get("url_com_utm", "")
    verifica("utm_campaign=BR_VENDAS_X" in url and "utm_content=AD01_IMG_A" in url and "utm_source=facebook" in url, "preparar: monta o link com UTM", url)
    verifica(dados.get("imagem", {}).get("dimensoes") == "1080x1350", "preparar: lê as dimensões do PNG")

    r = rodar(PREPARAR, ["--imagem", str(j4x5), "--formato", "4x5", "--url", ok_url])
    verifica(r.returncode == 0, "preparar: lê as dimensões de um JPEG", r.stderr + r.stdout[-200:])

    r = rodar(PREPARAR, ["--imagem", str(p4x5), "--formato", "4x5", "--url", base + "/destino/redir"])
    dados = json.loads(r.stdout) if r.stdout.strip() else {}
    verifica(r.returncode == 0 and dados.get("destino", {}).get("url_final", "").endswith("/destino/ok"), "preparar: segue o redirecionamento", r.stdout[-200:])

    r = rodar(PREPARAR, ["--imagem", str(p4x5), "--formato", "4x5", "--url", base + "/destino/erro"])
    verifica(r.returncode == 2, "preparar: página que dá 404 bloqueia (código 2)", r.returncode)

    r = rodar(PREPARAR, ["--imagem", str(p1x1), "--formato", "4x5", "--url", ok_url])
    verifica(r.returncode == 2 and "dimensões diferentes" in r.stdout, "preparar: imagem do tamanho errado bloqueia (código 2)", r.stdout[-200:])

    r = rodar(PREPARAR, ["--imagem", str(pasta / "nao-existe.png"), "--formato", "4x5", "--url", ok_url])
    verifica(r.returncode == 2, "preparar: arquivo de imagem inexistente bloqueia")

    r = rodar(PREPARAR, ["--url", ok_url + "?utm_source=outro", "--campanha", "C", "--anuncio", "A"])
    dados = json.loads(r.stdout) if r.stdout.strip() else {}
    verifica("utm_source=outro" in dados.get("url_com_utm", "") and "utm_source=facebook" not in dados.get("url_com_utm", "")
             and any("utm_source" in a for a in dados.get("avisos", [])), "preparar: não sobrescreve UTM que já existe", dados.get("url_com_utm"))

    r = rodar(PREPARAR, ["--url", "file:///etc/passwd"])
    verifica(r.returncode != 0 and "http" in r.stderr, "preparar: recusa endereço que não é http ou https")

    r = rodar(PREPARAR, ["--url", "http://127.0.0.1:1/nada", "--sem-rede"])
    dados = json.loads(r.stdout) if r.stdout.strip() else {}
    verifica(r.returncode == 0 and any("NÃO conferida" in a for a in dados.get("avisos", [])), "preparar: --sem-rede avisa que não conferiu a página")

    r = rodar(PREPARAR, ["--url", "http://127.0.0.1:1/nada", "--tempo", "3"])
    verifica(r.returncode == 2, "preparar: página que não abre bloqueia (código 2)")

    r = rodar(PREPARAR, ["--url", ok_url, "--anuncio", "nome com espaço", "--sem-rede"])
    verifica("espaços" in r.stdout, "preparar: avisa nome com espaços")


def principal():
    servidor = falso.iniciar()
    base = "http://%s:%s" % servidor.server_address
    print("== insights.py")
    testar_insights(base)
    print("== preparar.py")
    testar_preparar(base)
    print("== render.py")
    testar_render()
    print("\n%s (%d falha(s), %d pulado(s))" % ("tudo certo" if not falhas else "COM FALHAS", falhas, puladas))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    principal()
