---
name: lumini-metricas-meta-ads
description: Lê os resultados da Meta Ads em modo somente leitura (gasto, vendas, custo por venda, anúncios e posicionamentos) e confere com a plataforma de vendas. Use quando a pessoa perguntar "como estamos?", "como foi ontem/hoje?", "quanto gastei?", "quais anúncios vendem?", "quais posicionamentos mais venderam?", "analise a campanha" ou pedir qualquer resultado de campanha da Meta.
---

# Métricas da Meta Ads (somente leitura)

Esta skill só **lê**. Para alterar campanhas, use a skill `lumini-otimizacao-de-campanhas`.

## Antes de começar

1. **Leia a configuração da conta** (`lumini-config.md`, veja `config/config.exemplo.md` do repositório). Dela vêm: conta de anúncios, moeda, fuso, plataforma de vendas, como cruzar vendas com anúncios e a janela de atribuição. Se faltar algo, pergunte e ofereça salvar a resposta no arquivo.
2. **Confirme a conta e o Pixel** do produto pedido. Se houver mais de uma possibilidade, pergunte antes de consultar. *Porque* misturar contas ou Pixels distorce o custo por venda.
3. **O token** fica na variável `META_SYSTEM_USER_TOKEN` (ou no arquivo apontado por `META_SYSTEM_USER_TOKEN_FILE`). Nunca imprima, repita, cole no chat nem grave em arquivo.

## Procedimento

1. **Use o script `scripts/insights.py`** (ao lado deste arquivo). Ele já faz o que antes era manual: envia o token no cabeçalho (nunca na URL), segue as páginas de resultado, tenta de novo em limite de uso, escolhe **um só** tipo de compra para não contar em dobro e calcula custo por venda, CTR, CPC e ROAS. Rode sempre assim, em modo isolado:

   ```bash
   python3 -I scripts/insights.py --conta act_123 --periodo yesterday --nivel ad
   python3 -I scripts/insights.py --conta act_123 --periodo last_7d --nivel account --quebra dia
   python3 -I scripts/insights.py --conta act_123 --desde 2026-11-27 --ate 2026-11-30 --nivel ad --quebra posicionamento
   python3 -I scripts/insights.py --conta act_123 --periodo last_7d --janela 7d_click,1d_view --json
   ```

   Opções: `--nivel account|campaign|adset|ad`, `--quebra nenhuma|posicionamento|hora|dia`, `--janela` (atribuição), `--json`. Rode `--help` para a lista completa. A quebra por hora só entra quando a pessoa pedir.
2. **Confirme as vendas na plataforma de checkout** (por exemplo Hotmart, Kiwify, Eduzz ou Cakto). Ela é a fonte de verdade: a Meta costuma contar compra em duplicidade. Se divergirem, mostre os dois números e explique. Para ligar a venda ao anúncio, use o que a configuração diz (por exemplo `utm_content` com o nome do anúncio). Para deduplicar, o valor com centavos de cada compra costuma ser único.
3. **Separe por posicionamento** (`--quebra posicionamento`) e confira se a soma bate com o total da conta. Vendas sem posicionamento entram como linha própria, "não atribuídas".
4. **Se a Meta mostrar vendas a mais** do que a plataforma, procure a causa antes de concluir: veja `docs/armadilhas.md` (compra duplicada no pixel).
5. **Só leia.** Não crie, pause, edite nem arquive nada. Isso é da skill de otimização, com aprovação.

## Como interpretar

- **Dia em andamento:** o script avisa "PARCIAL". Informe o horário da coleta. *Porque* os números mudam ao longo do dia.
- **Dados pouco maduros:** não recomende cortar um anúncio antes de ele gastar o mínimo para julgar (da configuração, por padrão 3 vezes o custo por venda alvo). Diga que o dado é cedo demais.
- **Frequência:** perto de 1,2 a 1,3 por dia indica que o público não está saturado.
- **Moeda e fuso:** confirme antes de comparar valores entre países ou dias.
- **Janela de atribuição:** use a mesma ao comparar períodos. A diferença entre Meta e checkout também vem dela.
- **Poucas vendas:** uma venda muda muito o resultado. Diga isso junto a qualquer conclusão.

## Formato da resposta

Comece pelo resultado principal e use tabelas. Valores em R$ (duas casas) ou na moeda da conta, e `—` quando não houver venda.

**1. Resultado por dia, com vendas da plataforma de checkout**

| Dia | Gasto | Vendas | Líquido | Sobra após anúncios | Custo por venda |
|---|---:|---:|---:|---:|---:|

*Líquido* = o que a plataforma pagou depois das taxas. *Sobra* = líquido menos o gasto em anúncios. Marque o dia em andamento como parcial.

**2. Por anúncio**

| Anúncio | Gasto | CTR link | CPC link | Vendas reais | Custo por venda |
|---|---:|---:|---:|---:|---:|

**3. Por posicionamento** (quando pedido), com total e soma batendo.

**4. O que mudou e o que fazer.** Termine com uma ação sugerida e marque o que **não** foi alterado. Indique a fonte de cada número (Meta ou plataforma de vendas).

## Verificação antes de entregar

- Custo por venda = gasto ÷ vendas confirmadas, com a mesma base.
- A soma dos posicionamentos é igual ao total da conta no período.
- As vendas usadas são as confirmadas na plataforma, ou a divergência foi explicada.
- O período parcial está marcado.
- Nenhum token, ID sensível ou caminho de credencial aparece na resposta.
