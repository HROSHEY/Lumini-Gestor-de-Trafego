#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lumini: confere um anúncio ANTES de publicar. Só biblioteca padrão, nenhuma escrita na Meta.

Confere:
  1. as dimensões da imagem (PNG ou JPEG) contra o formato do anúncio;
  2. se a página de destino abre (segue redirecionamentos);
  3. monta o link com UTM (utm_content com o nome do anúncio, para cruzar com a plataforma de vendas).

Saída em JSON. Código 0 = tudo certo. Código 2 = algo falhou: NÃO publique.

Exemplo:
  python3 -I preparar.py --imagem arte.png --formato 4x5 --url https://exemplo.com/oferta \\
      --campanha BR_VENDAS_OFERTA-A_01-12 --anuncio AD02_IMG_GANCHO-DINHEIRO_V1
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

FORMATOS = {"1x1": (1080, 1080), "4x5": (1080, 1350), "4x5-alta": (1086, 1448), "9x16": (1080, 1920)}


def tamanho_png(dados):
    if dados[:8] != b"\x89PNG\r\n\x1a\n" or len(dados) < 24:
        return None
    return int.from_bytes(dados[16:20], "big"), int.from_bytes(dados[20:24], "big")


def tamanho_jpeg(dados):
    if dados[:2] != b"\xff\xd8":
        return None
    i = 2
    while i < len(dados) - 9:
        if dados[i] != 0xFF:
            i += 1
            continue
        marcador = dados[i + 1]
        if marcador in (0xD8, 0x01) or 0xD0 <= marcador <= 0xD7:
            i += 2
            continue
        comprimento = int.from_bytes(dados[i + 2:i + 4], "big")
        if 0xC0 <= marcador <= 0xCF and marcador not in (0xC4, 0xC8, 0xCC):
            altura = int.from_bytes(dados[i + 5:i + 7], "big")
            largura = int.from_bytes(dados[i + 7:i + 9], "big")
            return largura, altura
        i += 2 + comprimento
    return None


def conferir_imagem(caminho, esperado):
    resultado = {"arquivo": caminho, "ok": False}
    if not os.path.isfile(caminho):
        resultado["erro"] = "arquivo não encontrado"
        return resultado
    with open(caminho, "rb") as f:
        dados = f.read(2 * 1024 * 1024)
    tamanho = tamanho_png(dados) or tamanho_jpeg(dados)
    if not tamanho:
        resultado["erro"] = "não é um PNG nem um JPEG válido"
        return resultado
    resultado["dimensoes"] = "%dx%d" % tamanho
    resultado["kb"] = os.path.getsize(caminho) // 1024
    if esperado:
        resultado["esperado"] = "%dx%d" % esperado
        resultado["ok"] = tamanho == esperado
        if not resultado["ok"]:
            resultado["erro"] = "dimensões diferentes do formato pedido"
    else:
        resultado["ok"] = True
    return resultado


def conferir_destino(url, tempo):
    resultado = {"url": url, "ok": False}
    requisicao = urllib.request.Request(url, headers={"User-Agent": "lumini-preparar/1.0", "Accept": "text/html,*/*"}, method="GET")
    try:
        with urllib.request.urlopen(requisicao, timeout=tempo) as resposta:
            resposta.read(1024)
            resultado["status"] = resposta.status
            resultado["url_final"] = resposta.geturl()
            resultado["ok"] = 200 <= resposta.status < 400
    except urllib.error.HTTPError as e:
        resultado["status"] = e.code
        resultado["erro"] = "a página respondeu HTTP %d" % e.code
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        resultado["erro"] = "não consegui abrir a página: %s" % getattr(e, "reason", e)
    return resultado


def com_utm(url, campanha, anuncio, fonte, meio):
    """Acrescenta os parâmetros UTM sem sobrescrever os que já existem."""
    partes = urllib.parse.urlsplit(url)
    consulta = urllib.parse.parse_qsl(partes.query, keep_blank_values=True)
    existentes = {k for k, _ in consulta}
    avisos = []
    desejados = [("utm_source", fonte), ("utm_medium", meio), ("utm_campaign", campanha), ("utm_content", anuncio)]
    for chave, valor in desejados:
        if not valor:
            continue
        if chave in existentes:
            avisos.append("o link já tem %s; mantive o valor original" % chave)
        else:
            consulta.append((chave, valor))
    novo = urllib.parse.urlunsplit((partes.scheme, partes.netloc, partes.path, urllib.parse.urlencode(consulta), partes.fragment))
    return novo, avisos


def principal():
    p = argparse.ArgumentParser(description="Confere um anúncio antes de publicar (somente leitura).")
    p.add_argument("--url", required=True, help="página de destino (http ou https)")
    p.add_argument("--imagem", help="arquivo PNG ou JPEG da arte")
    p.add_argument("--formato", choices=sorted(FORMATOS), help="formato esperado da imagem")
    p.add_argument("--dimensoes", help="LxA esperado, ex.: 1080x1350 (alternativa a --formato)")
    p.add_argument("--campanha", help="nome da campanha (vira utm_campaign)")
    p.add_argument("--anuncio", help="nome do anúncio (vira utm_content)")
    p.add_argument("--fonte", default="facebook", help="utm_source (padrão: facebook)")
    p.add_argument("--meio", default="paid", help="utm_medium (padrão: paid)")
    p.add_argument("--sem-rede", action="store_true", help="não abre a página de destino")
    p.add_argument("--tempo", type=float, default=15.0, help="limite de espera ao abrir a página, em segundos")
    args = p.parse_args()

    partes = urllib.parse.urlsplit(args.url)
    if partes.scheme not in ("http", "https") or not partes.netloc:
        sys.exit("ERRO: --url precisa começar com http:// ou https://")

    esperado = FORMATOS.get(args.formato) if args.formato else None
    if args.dimensoes:
        try:
            largura, altura = args.dimensoes.lower().split("x")
            esperado = (int(largura), int(altura))
        except ValueError:
            sys.exit("ERRO: use --dimensoes no formato LxA, por exemplo 1080x1350")

    avisos = []
    saida = {"ok": True}
    if args.imagem:
        saida["imagem"] = conferir_imagem(args.imagem, esperado)
        saida["ok"] = saida["ok"] and saida["imagem"]["ok"]
    if not args.sem_rede:
        saida["destino"] = conferir_destino(args.url, args.tempo)
        saida["ok"] = saida["ok"] and saida["destino"]["ok"]
    else:
        avisos.append("página de destino NÃO conferida (--sem-rede)")
    for nome, valor in (("campanha", args.campanha), ("anúncio", args.anuncio)):
        if valor and " " in valor:
            avisos.append("o nome do %s tem espaços; use _ ou - para facilitar o cruzamento com a plataforma de vendas" % nome)
    saida["url_com_utm"], extras = com_utm(args.url, args.campanha, args.anuncio, args.fonte, args.meio)
    saida["avisos"] = avisos + extras
    print(json.dumps(saida, ensure_ascii=False, indent=2))
    sys.exit(0 if saida["ok"] else 2)


if __name__ == "__main__":
    principal()
