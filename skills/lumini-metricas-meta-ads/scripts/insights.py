#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lumini: consulta de insights da Meta Ads. SOMENTE LEITURA, só com a biblioteca padrão.

- O token vem da variável META_SYSTEM_USER_TOKEN (ou do arquivo apontado por
  META_SYSTEM_USER_TOKEN_FILE). Nunca é aceito por argumento nem impresso.
- O token vai no cabeçalho Authorization, nunca na URL.
- Só faz requisições GET.

Exemplos:
  python3 -I insights.py --conta act_123 --periodo yesterday --nivel ad
  python3 -I insights.py --conta act_123 --periodo last_7d --nivel account --quebra dia
  python3 -I insights.py --conta act_123 --desde 2026-11-27 --ate 2026-11-30 --quebra posicionamento
"""
import argparse
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

VERSAO_PADRAO = os.environ.get("META_GRAPH_VERSION", "v27.0")
BASE_PADRAO = "https://graph.facebook.com"
# Só um tipo de compra é usado por vez, para não somar o mesmo evento duas vezes.
PREFERENCIA_COMPRA = ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")
PRESETS = (
    "today", "yesterday", "last_3d", "last_7d", "last_14d", "last_28d", "last_30d",
    "this_month", "last_month", "this_week_mon_today", "last_week_mon_sun",
)
PRESETS_PARCIAIS = {"today", "this_month", "this_week_mon_today", "this_week_sun_today", "this_quarter", "this_year"}
CODIGOS_TEMPORARIOS = {1, 2, 4, 17, 32, 613}

TOKEN = ""


class Erro(Exception):
    """Erro esperado, com mensagem pronta para o usuário."""


def redigir(texto):
    """Remove o token de qualquer texto que vá para a tela."""
    texto = str(texto)
    if TOKEN:
        texto = texto.replace(TOKEN, "***")
    return re.sub(r"(access_token=)[^&\s]+", r"\1***", texto)


def ler_token():
    token = os.environ.get("META_SYSTEM_USER_TOKEN", "").strip()
    if not token:
        caminho = os.environ.get("META_SYSTEM_USER_TOKEN_FILE", "").strip()
        if caminho:
            try:
                with open(caminho, encoding="utf-8") as f:
                    token = f.readline().strip()
            except OSError as e:
                raise Erro("Não consegui ler o arquivo do token: %s" % e.strerror)
    if not token:
        raise Erro("Token não encontrado. Defina META_SYSTEM_USER_TOKEN (ou META_SYSTEM_USER_TOKEN_FILE).")
    return token


def pedir(url, tentativas=4):
    """GET com o token no cabeçalho. Tenta de novo em limite de uso e erros temporários."""
    espera = float(os.environ.get("LUMINI_ESPERA_BASE", "2"))
    requisicao = urllib.request.Request(
        url,
        headers={
            "Authorization": "Bearer " + TOKEN,
            "Accept": "application/json",
            "User-Agent": "lumini-insights/1.0",
        },
        method="GET",
    )
    for tentativa in range(tentativas):
        try:
            with urllib.request.urlopen(requisicao, timeout=60) as resposta:
                return json.loads(resposta.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            corpo = e.read().decode("utf-8", "replace")
            try:
                erro = json.loads(corpo).get("error", {})
            except ValueError:
                erro = {}
            codigo = erro.get("code")
            temporario = e.code in (429, 500, 502, 503, 504) or codigo in CODIGOS_TEMPORARIOS
            if temporario and tentativa < tentativas - 1:
                time.sleep(espera)
                espera *= 2
                continue
            dica = ""
            if codigo == 190:
                dica = " O token é inválido ou expirou: gere outro no usuário do sistema."
            elif codigo in (10, 200, 294):
                dica = " Falta permissão: o usuário do sistema precisa de acesso à conta e da permissão ads_read."
            elif codigo == 100:
                dica = " Parâmetro inválido: confira a conta, o período e a versão da API."
            raise Erro("A Meta recusou a consulta (HTTP %s, código %s): %s.%s" % (
                e.code, codigo, redigir(erro.get("message") or "sem detalhes"), dica))
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if tentativa < tentativas - 1:
                time.sleep(espera)
                espera *= 2
                continue
            raise Erro("Falha de conexão com a Meta: %s" % redigir(e))
    raise Erro("Não consegui consultar a Meta.")


def sem_token_na_url(url, base):
    """A próxima página pode vir com access_token na URL: tira o token e confere o servidor."""
    partes = urllib.parse.urlsplit(url)
    if partes.netloc != urllib.parse.urlsplit(base).netloc:
        raise Erro("A Meta apontou a próxima página para outro servidor. Parei por segurança.")
    consulta = [(k, v) for k, v in urllib.parse.parse_qsl(partes.query, keep_blank_values=True) if k != "access_token"]
    return urllib.parse.urlunsplit((partes.scheme, partes.netloc, partes.path, urllib.parse.urlencode(consulta), partes.fragment))


def numero(valor):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return 0.0


def compras(linha):
    """Devolve (tipo usado, quantidade, receita, quantos tipos vieram) escolhendo UM tipo de compra."""
    acoes = {a.get("action_type"): numero(a.get("value")) for a in linha.get("actions") or []}
    valores = {a.get("action_type"): numero(a.get("value")) for a in linha.get("action_values") or []}
    presentes = [t for t in PREFERENCIA_COMPRA if t in acoes]
    if not presentes:
        return None, 0.0, 0.0, 0
    tipo = presentes[0]
    return tipo, acoes[tipo], valores.get(tipo, 0.0), len(presentes)


def campos_para(nivel):
    base = ["spend", "impressions", "reach", "frequency", "inline_link_clicks", "actions", "action_values", "account_currency"]
    nomes = {
        "campaign": ["campaign_id", "campaign_name"],
        "adset": ["campaign_name", "adset_id", "adset_name"],
        "ad": ["campaign_name", "adset_name", "ad_id", "ad_name"],
    }
    return base + nomes.get(nivel, [])


def montar_url(args, versao):
    params = {
        "fields": ",".join(campos_para(args.nivel)),
        "level": args.nivel,
        "limit": "500",
    }
    if args.desde and args.ate:
        params["time_range"] = json.dumps({"since": args.desde, "until": args.ate})
    else:
        params["date_preset"] = args.periodo
    if args.quebra == "posicionamento":
        params["breakdowns"] = "publisher_platform,platform_position"
    elif args.quebra == "hora":
        params["breakdowns"] = "hourly_stats_aggregated_by_advertiser_time_zone"
    elif args.quebra == "dia":
        params["time_increment"] = "1"
    if args.janela:
        params["action_attribution_windows"] = args.janela
    return "%s/%s/%s/insights?%s" % (args.base_url.rstrip("/"), versao, args.conta, urllib.parse.urlencode(params))


def coletar(args, versao):
    url = montar_url(args, versao)
    linhas = []
    paginas = 0
    while url:
        dados = pedir(url)
        paginas += 1
        linhas.extend(dados.get("data") or [])
        proxima = (dados.get("paging") or {}).get("next")
        url = sem_token_na_url(proxima, args.base_url) if proxima else None
        if paginas >= 50:
            raise Erro("Muitas páginas de resultado. Reduza o período ou o nível.")
    return linhas, paginas


def rotulo(linha, args):
    nome = linha.get("ad_name") or linha.get("adset_name") or linha.get("campaign_name") or "Conta"
    if args.quebra == "posicionamento":
        extra = "%s / %s" % (linha.get("publisher_platform", "?"), linha.get("platform_position", "?"))
        return extra if nome == "Conta" else "%s | %s" % (nome, extra)
    if args.quebra == "hora":
        hora = str(linha.get("hourly_stats_aggregated_by_advertiser_time_zone", "?"))[:5]
        return hora if nome == "Conta" else "%s | %s" % (nome, hora)
    if args.quebra == "dia":
        dia = linha.get("date_start", "?")
        return dia if nome == "Conta" else "%s | %s" % (nome, dia)
    return nome


def derivar(gasto, impressoes, cliques_link, vendas, receita):
    return {
        "gasto": round(gasto, 2),
        "impressoes": int(impressoes),
        "cliques_link": int(cliques_link),
        "ctr_link_pct": round(100.0 * cliques_link / impressoes, 2) if impressoes else None,
        "cpc_link": round(gasto / cliques_link, 2) if cliques_link else None,
        "cpm": round(1000.0 * gasto / impressoes, 2) if impressoes else None,
        "vendas_meta": int(vendas) if vendas == int(vendas) else vendas,
        "receita_meta": round(receita, 2),
        "custo_por_venda": round(gasto / vendas, 2) if vendas else None,
        "roas": round(receita / gasto, 2) if gasto and receita else None,
    }


def processar(linhas, args):
    saida = []
    tipos = set()
    repetido = False
    moeda = None
    total = {"gasto": 0.0, "impressoes": 0.0, "cliques": 0.0, "vendas": 0.0, "receita": 0.0}
    for linha in linhas:
        tipo, vendas, receita, quantos_tipos = compras(linha)
        if tipo:
            tipos.add(tipo)
        if quantos_tipos > 1:
            repetido = True
        moeda = moeda or linha.get("account_currency")
        gasto = numero(linha.get("spend"))
        impressoes = numero(linha.get("impressions"))
        cliques = numero(linha.get("inline_link_clicks"))
        item = {"item": rotulo(linha, args), "frequencia": round(numero(linha.get("frequency")), 2) or None}
        item.update(derivar(gasto, impressoes, cliques, vendas, receita))
        saida.append(item)
        total["gasto"] += gasto
        total["impressoes"] += impressoes
        total["cliques"] += cliques
        total["vendas"] += vendas
        total["receita"] += receita
    saida.sort(key=lambda i: i["gasto"], reverse=True)
    soma = {"item": "TOTAL"}
    soma.update(derivar(total["gasto"], total["impressoes"], total["cliques"], total["vendas"], total["receita"]))
    return saida, soma, sorted(tipos), moeda, repetido


def formatar(valor, casas, moeda, prefixo=""):
    if valor is None:
        return "—"
    texto = ("{:,.%df}" % casas).format(valor)
    if moeda == "BRL":
        texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return prefixo + texto


def tabela(linhas, total, moeda):
    simbolo = "R$ " if moeda == "BRL" else ((moeda or "") + " ")
    cab = ["Item", "Gasto", "CTR link", "CPC link", "Vendas (Meta)", "Custo/venda", "ROAS"]
    saida = ["| " + " | ".join(cab) + " |", "|" + "|".join(["---"] + ["---:"] * (len(cab) - 1)) + "|"]
    for l in linhas + [total]:
        celulas = [
            l["item"].replace("|", "/"),
            formatar(l["gasto"], 2, moeda, simbolo),
            formatar(l["ctr_link_pct"], 2, moeda) + ("%" if l["ctr_link_pct"] is not None else ""),
            formatar(l["cpc_link"], 2, moeda, simbolo),
            formatar(l["vendas_meta"], 0 if isinstance(l["vendas_meta"], int) else 2, moeda),
            formatar(l["custo_por_venda"], 2, moeda, simbolo),
            formatar(l["roas"], 2, moeda),
        ]
        if l is total:
            celulas = ["**%s**" % c for c in celulas]
        saida.append("| " + " | ".join(celulas) + " |")
    return "\n".join(saida)


def parse_args():
    p = argparse.ArgumentParser(description="Insights da Meta Ads (somente leitura).")
    p.add_argument("--conta", required=True, help="ID da conta de anúncios (act_123 ou só os números)")
    p.add_argument("--periodo", default="last_7d", choices=PRESETS, help="período pronto da Meta (padrão: last_7d)")
    p.add_argument("--desde", help="data inicial AAAA-MM-DD (use com --ate)")
    p.add_argument("--ate", help="data final AAAA-MM-DD (use com --desde)")
    p.add_argument("--nivel", default="ad", choices=("account", "campaign", "adset", "ad"))
    p.add_argument("--quebra", default="nenhuma", choices=("nenhuma", "posicionamento", "hora", "dia"))
    p.add_argument("--janela", help="janela de atribuição, ex.: 7d_click,1d_view")
    p.add_argument("--versao", default=VERSAO_PADRAO, help="versão da Graph API (padrão: %s)" % VERSAO_PADRAO)
    p.add_argument("--json", action="store_true", help="imprime JSON em vez de tabela")
    p.add_argument("--base-url", default=BASE_PADRAO, help="somente para testes")
    args = p.parse_args()
    if bool(args.desde) != bool(args.ate):
        p.error("use --desde e --ate juntos")
    for d in (args.desde, args.ate):
        if d and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            p.error("datas devem estar no formato AAAA-MM-DD")
    if not args.conta.startswith("act_"):
        if not args.conta.isdigit():
            p.error("--conta deve ser act_123 ou só números")
        args.conta = "act_" + args.conta
    return args


def principal():
    global TOKEN
    args = parse_args()
    TOKEN = ler_token()
    linhas, paginas = coletar(args, args.versao)
    itens, total, tipos, moeda, repetido = processar(linhas, args)

    agora = datetime.datetime.now().astimezone()
    parcial = (not args.desde and args.periodo in PRESETS_PARCIAIS) or (
        args.ate and args.ate >= agora.date().isoformat())
    aviso = []
    if parcial:
        aviso.append("Resultado PARCIAL (período em andamento). Coletado em %s." % agora.strftime("%d/%m/%Y %H:%M %Z"))
    if repetido:
        aviso.append("A Meta enviou mais de um tipo de compra para os mesmos anúncios (o mesmo evento aparece com nomes diferentes). Usei só '%s' para não contar em dobro." % ", ".join(tipos))
    meta = {
        "conta": args.conta, "periodo": ("%s a %s" % (args.desde, args.ate)) if args.desde else args.periodo,
        "nivel": args.nivel, "quebra": args.quebra, "moeda": moeda, "tipo_de_compra_usado": tipos[0] if tipos else None,
        "paginas": paginas, "parcial": bool(parcial), "coletado_em": agora.isoformat(timespec="seconds"),
        "janela_de_atribuicao": args.janela or "padrão da Meta",
        "fonte": "Meta Ads (somente leitura). Confirme as vendas na plataforma de checkout.",
    }
    if args.json:
        print(json.dumps({"meta": meta, "linhas": itens, "total": total, "avisos": aviso}, ensure_ascii=False, indent=2))
        return
    print("Conta %s | período: %s | nível: %s | quebra: %s | moeda: %s" % (
        meta["conta"], meta["periodo"], meta["nivel"], meta["quebra"], moeda or "?"))
    print("Janela de atribuição: %s\n" % meta["janela_de_atribuicao"])
    if not itens:
        print("Nenhum dado no período.")
    else:
        print(tabela(itens, total, moeda))
    for a in aviso:
        print("\nAviso: " + a)
    print("\nFonte: Meta Ads (somente leitura). Confirme as vendas na plataforma de checkout.")


if __name__ == "__main__":
    try:
        principal()
    except Erro as e:
        sys.stderr.write("ERRO: %s\n" % redigir(e))
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)
    except Exception as e:  # noqa: BLE001
        sys.stderr.write("ERRO inesperado: %s\n" % redigir(repr(e)))
        sys.exit(1)
