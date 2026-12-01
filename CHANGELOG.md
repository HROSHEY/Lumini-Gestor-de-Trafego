# Histórico de versões

## 2.1.0

### Novidades
- **Níveis de autonomia** (`analista`, `aprovar`, `autonomo`) no arquivo de configuração. O agente passa a poder **trabalhar por você**: no nível autônomo ele cria, publica, pausa e ajusta sozinho, **dentro de limites que você define**, e relata depois.
- **Nova skill `lumini-publicacao-de-anuncios`:** cria a mídia, o criativo e o anúncio na Meta (sempre **pausado**), confere tudo, evita duplicados e ativa conforme o nível de autonomia. Reprovação da Meta: corrige uma vez, e se persistir, pausa e relata. Nunca tenta contornar a revisão.
- **Novo script `preparar.py`:** confere as dimensões da imagem (PNG e JPEG), abre a página de destino (segue redirecionamentos) e monta o link com UTM sem sobrescrever os existentes. Bloqueia a publicação com código 2.
- **Seção Autonomia e Publicação** em `config/config.exemplo.md`: interruptor geral, limites obrigatórios, o que o agente pode e não pode fazer, horário de trabalho e condições de parada.
- **Paradas obrigatórias:** teto de gasto, restrição na conta, reprovações seguidas, custo por venda acima do teto e erros repetidos do MCP.
- README com a seção "Um agente completo: pesquisar, pensar, criar e publicar".

### Mudanças
- As skills de otimização e de variações passam a respeitar o nível de autonomia, em vez de sempre esperar aprovação.
- O nível autônomo só vale com **todos os limites** preenchidos e o interruptor ligado. Se faltar algum, o agente volta para `aprovar`.

### Testes
- 12 novos testes do `preparar.py`, rodados com o servidor de mentira: imagem do tamanho errado, página com 404, redirecionamento, JPEG, UTM existente, endereço que não é http e página que não abre.

## 2.0.0

### Novidades
- **Nova skill `lumini-otimizacao-de-campanhas`:** analisa, diagnostica, propõe e só executa o que você aprovar. Inclui prioridades para escalar, classificação dos anúncios e registro do antes e depois.
- **Scripts prontos e testados:** `insights.py` (consulta da Meta, só leitura) e `render.py` (arte em PNG nas dimensões exatas). Só biblioteca padrão do Python.
- **Arquivo de configuração da conta** (`config/config.exemplo.md`): conta, plataforma de vendas, metas, regras e padrão de nomes, sem expor seus dados no repositório.
- **Modelos prontos:** `criativo.html` (1x1, 4x5, 9x16) e `banner-checkout.html`.
- **Passo do Gemini** na skill de variações, com guia de imagem de base sem texto.
- **Plano de teste, ganchos e padrão de nomes** na skill de variações.
- **Idiomas e moeda** na skill de banners (espanhol para a América Latina).
- **`docs/armadilhas.md`:** lições reais sobre medição, campanha, criativo e segurança.
- **`testes/`:** servidor de mentira, testes automáticos e prompts de teste das skills.

### Segurança
- O token passa a ir no cabeçalho `Authorization`, **nunca na URL**, e o script remove `access_token` das páginas seguintes.
- O script só faz requisições `GET`, nunca imprime o token e recusa seguir um link de outro servidor.

### Melhorias
- Descrições reescritas com as frases que as pessoas realmente falam, para as skills serem acionadas com mais facilidade.
- A skill de métricas passa a conferir a venda na plataforma de checkout, a janela de atribuição e o dia parcial.

### Mudanças que quebram
- As skills de métricas e variações agora esperam o arquivo `lumini-config.md`.
- O renderizador usa o Chrome, Chromium ou Edge instalado, em vez de exigir o Playwright.

## 1.0.0
- Primeira versão: métricas (somente leitura), variações de anúncio e tradução de banners.
