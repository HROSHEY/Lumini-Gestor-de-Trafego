#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Servidor de mentira que imita a Graph API da Meta, só para testar os scripts.
Não fala com a internet e não usa nenhum dado real."""
import json
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN_DE_TESTE = "TOKEN-DE-TESTE-123"
LOG = []
ESTADO = {"limite_enviado": False}


def acoes(compras):
    # A Meta costuma mandar o mesmo evento em tipos diferentes. Somar daria 3x.
    return [{"action_type": t, "value": str(compras)} for t in ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")]


def valores(receita):
    return [{"action_type": t, "value": str(receita)} for t in ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")]


PAGINA_1 = [
    {"ad_id": "1", "ad_name": "AD01_IMG_A", "campaign_name": "C1", "adset_name": "S1", "spend": "50.00", "impressions": "10000",
     "inline_link_clicks": "500", "reach": "8000", "frequency": "1.25", "actions": acoes(5), "action_values": valores(135),
     "account_currency": "BRL", "date_start": "2026-11-27", "date_stop": "2026-11-27"},
    {"ad_id": "2", "ad_name": "AD02_IMG_B", "campaign_name": "C1", "adset_name": "S1", "spend": "30.00", "impressions": "6000",
     "inline_link_clicks": "240", "reach": "5000", "frequency": "1.2", "actions": acoes(1), "action_values": valores(27),
     "account_currency": "BRL", "date_start": "2026-11-27", "date_stop": "2026-11-27"},
]
PAGINA_2 = [
    {"ad_id": "3", "ad_name": "AD03_VID_C", "campaign_name": "C1", "adset_name": "S2", "spend": "20.00", "impressions": "4000",
     "inline_link_clicks": "100", "reach": "3500", "frequency": "1.1", "actions": [], "action_values": [],
     "account_currency": "BRL", "date_start": "2026-11-27", "date_stop": "2026-11-27"},
]


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def responder(self, status, corpo):
        dados = json.dumps(corpo).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_POST(self):  # o servidor recusa qualquer escrita
        LOG.append({"metodo": "POST", "caminho": self.path})
        self.responder(405, {"error": {"message": "somente leitura", "code": 3}})

    do_PUT = do_DELETE = do_POST

    def destino(self, caminho):
        """Páginas de destino de mentira para testar o preparar.py."""
        if caminho == "/destino/ok":
            corpo = b"<html><body>oferta</body></html>"
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif caminho == "/destino/redir":
            self.send_response(302)
            self.send_header("Location", "/destino/ok")
            self.send_header("Content-Length", "0")
            self.end_headers()
        else:
            self.responder(404, {"erro": "página não encontrada"})

    def do_GET(self):
        caminho = urllib.parse.urlsplit(self.path)
        consulta = urllib.parse.parse_qs(caminho.query)
        if caminho.path == "/__log":
            return self.responder(200, LOG)
        if caminho.path.startswith("/destino/"):
            return self.destino(caminho.path)
        LOG.append({"metodo": "GET", "caminho": self.path, "auth": self.headers.get("Authorization", "")})
        conta = caminho.path.split("/")[2] if len(caminho.path.split("/")) > 2 else ""
        if conta == "act_333":
            return self.responder(400, {"error": {"message": "Invalid OAuth access token.", "code": 190}})
        if self.headers.get("Authorization") != "Bearer " + TOKEN_DE_TESTE:
            return self.responder(400, {"error": {"message": "Falta o token no cabeçalho", "code": 190}})
        if caminho.path.endswith("/insights"):
            if conta == "act_222" and not ESTADO["limite_enviado"]:
                ESTADO["limite_enviado"] = True
                return self.responder(400, {"error": {"message": "User request limit reached", "code": 17}})
            host = "http://%s:%s" % self.server.server_address
            if consulta.get("after") == ["P2"]:
                return self.responder(200, {"data": PAGINA_2})
            proxima = "%s%s?access_token=%s&after=P2&level=%s" % (host, caminho.path, TOKEN_DE_TESTE, (consulta.get("level") or ["ad"])[0])
            return self.responder(200, {"data": PAGINA_1, "paging": {"next": proxima}})
        if conta.startswith("act_"):
            return self.responder(200, {"currency": "BRL", "timezone_name": "America/Sao_Paulo", "id": conta})
        self.responder(404, {"error": {"message": "não encontrado", "code": 803}})


def iniciar():
    servidor = HTTPServer(("127.0.0.1", 0), Manipulador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return servidor


if __name__ == "__main__":
    s = iniciar()
    print("Servidor de teste em http://%s:%s (Ctrl+C para parar)" % s.server_address)
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
