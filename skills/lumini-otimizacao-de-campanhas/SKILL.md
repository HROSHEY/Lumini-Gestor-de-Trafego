---
name: lumini-otimizacao-de-campanhas
description: Analisa campanhas da Meta Ads, diagnostica o que está funcionando, propõe otimizações (pausar, escalar, ajustar orçamento, duplicar o campeão) e executa conforme o nível de autonomia da configuração: com a sua aprovação ou sozinho, dentro de limites. Use quando a pessoa pedir "otimiza a campanha", "vale a pena pausar esse anúncio?", "como escalo?", "preciso de escala", "o que está faltando para vender mais?" ou "aplica essas mudanças".
---

# Otimização de campanhas

Fluxo: **analisar → diagnosticar → propor → executar (conforme o nível) → conferir → registrar.**

## Níveis de autonomia (da configuração)

| Nível | O que o agente faz |
|---|---|
| **analista** | só analisa e propõe; você aplica no gerenciador |
| **aprovar** (padrão) | propõe e executa **só o que você aprovar** |
| **autonomo** | executa sozinho as ações permitidas, **dentro dos limites** da configuração, e relata depois |

**Condições do nível autônomo.** O `interruptor` está `ligado`, **todos os limites** da seção "Autonomia" estão preenchidos e a ação está marcada como permitida (`pode_pausar`, `pode_alterar_orcamento`, `pode_duplicar`). Se faltar algo, trate como **aprovar** e avise. Qualquer ação **fora** da lista permitida vira proposta, e o agente espera o seu "sim", mesmo no autônomo.

No autônomo, **prefira ações reversíveis** (pausar, reduzir, duplicar) e siga as **paradas obrigatórias** da skill `lumini-publicacao-de-anuncios`.

Para ler os números, use a skill `lumini-metricas-meta-ads` (script `insights.py`). Para criar novos criativos, use `lumini-variacoes-de-anuncio`.

## Pré-requisitos

- Token de **gestão** (`ads_read` e `ads_management`) e, para executar mudanças, o **MCP de anúncios da Meta** conectado. Sem isso, a skill só analisa e propõe, e você aplica no gerenciador.
- Arquivo de configuração (`lumini-config.md`) com **custo por venda alvo e teto, mínimo de gasto para julgar, limites e regras**. Se faltar, pergunte e ofereça salvar. Os valores de exemplo do arquivo são **sugestões**, não regras da Meta.

## Regras que valem sempre

1. **No nível aprovar, proponha, espere a aprovação e só então execute** (um "sim" claro). No autônomo, execute só o que está permitido e dentro dos limites, e transforme o resto em proposta.
2. **Uma mudança por vez**, e respeite o intervalo mínimo entre mudanças e o `maximo_de_mudancas_por_dia` da configuração.
3. **Não decida com poucos dados.** Só julgue um anúncio depois do mínimo de gasto da configuração. Não corte público, posicionamento ou horário com amostra pequena.
4. **A venda confirmada na plataforma de checkout manda**, não a da Meta. Se houver duplicidade, resolva a medição antes de escalar (veja `docs/armadilhas.md`).
5. **Não crie nada na conta por iniciativa própria** (campanhas, conjuntos, anúncios, conversões, públicos). Só com pedido explícito.
6. **Não apague.** Pause. Não mexa no campeão nem em nada de `nunca_mexer_em`, em nenhum nível, sem aprovação.
7. **Respeite o limite de gasto** da configuração e o limite configurado na própria conta de anúncios.
8. **Não mude o dia em andamento** como se fosse resultado final.

## Procedimento

1. **Ler a configuração e conferir a medição.** Rode o `insights.py` para os últimos 7 dias (`--nivel ad`) e por dia (`--nivel account --quebra dia`). Compare com a plataforma de checkout. Se a Meta mostrar mais vendas, **a medição vem primeiro**.
2. **Conferir o que mudou.** Liste as mudanças recentes (orçamento, artes, liga e desliga). Se o MCP oferecer o histórico de atividades da conta, use-o. Muitas mudanças em pouco tempo atrapalham a leitura.
3. **Checar saúde dos anúncios.** Para cada um, confira se o **link e a promessa batem com a página**. Um anúncio apontando para a página errada queima verba sem vender.
4. **Classificar cada anúncio:**

   | Classe | Critério (valores vêm da configuração) |
   |---|---|
   | **Vencedor** | custo por venda abaixo do alvo, com vendas confirmadas suficientes |
   | **Em teste** | ainda não gastou o mínimo para julgar |
   | **Perdedor** | gastou o mínimo e não vendeu, ou o custo por venda passou do teto |
   | **Quebrado** | link, página, preço ou promessa errados |

5. **Verificar saturação e entrega.** Frequência perto de 1,2 a 1,3 por dia indica que o público não está saturado. Veja a distribuição por posicionamento, idade e gênero, **sem restringir** com poucas vendas.
6. **Diagnosticar o que falta para escalar.** Use a lista de prioridades abaixo e diga em que ponto o negócio está.
7. **Montar a proposta** no formato abaixo. No nível **aprovar**, **pare para a aprovação**. No **autônomo**, separe as ações permitidas e dentro dos limites das que exigem aprovação.
8. **Executar** (só o aprovado, ou só o permitido no autônomo), uma mudança por vez, pelo MCP ou instruindo a pessoa. Depois, **leia a conta de volta** para confirmar que a mudança foi aplicada.
9. **Registrar** o antes e o depois (veja `referencias/registro-modelo.md`), **relatar** o que foi feito e o que ficou esperando aprovação, e combinar quando medir de novo.

## Prioridades para escalar (nesta ordem)

| Prioridade | Pergunta | O que fazer |
|---|---|---|
| 1 | A medição está correta? | desligar a fonte duplicada de compra |
| 2 | Há mais de um criativo bom? | criar novas ideias a partir do campeão |
| 3 | Existe um formato em vídeo curto? | cortar para 20 a 30 segundos, em vertical |
| 4 | Dá para ganhar mais por venda? | order bump, upsell, brinde |
| 5 | O checkout está bem ajustado? | meios de pagamento e textos |
| 6 | A página passa confiança? | remover prova social sem comprovação e corrigir erros de texto |
| 7 | Há pagamentos pendentes? | recuperar Pix e boleto não pagos |

Só **suba o orçamento** quando houver ao menos um vencedor claro, medição correta e poucas mudanças recentes. Prefira **duplicar o vencedor** em um conjunto novo a aumentar demais o orçamento do atual, e aumente em passos (veja `aumento_maximo_de_orcamento_por_passo` na configuração).

## Formato da proposta

**Resumo em uma frase:** o que está acontecendo e o que sugerir.

| # | Ação | Alvo | Motivo (com o número) | Risco | Como desfazer |
|---|---|---|---|---|---|
| 1 | pausar / escalar / ajustar / duplicar | nome do anúncio ou conjunto | ex.: gastou X, 0 vendas na plataforma | baixo / médio / alto | reativar / voltar ao valor anterior |

Depois: **"O que NÃO vou alterar"**. No nível aprovar, termine com **"Posso aplicar a ação 1?"**; no autônomo, com **"O que apliquei e o que espera o seu sim"**. Marque dados parciais ou incertos.

## Verificação antes de entregar

- Todo número tem fonte (Meta ou plataforma de vendas) e período.
- A medição foi conferida e a duplicidade, tratada ou avisada.
- As regras da configuração foram aplicadas, sem valores inventados.
- Cada ação tem motivo, risco e forma de desfazer.
- Nada foi alterado fora do que o nível de autonomia permite (aprovação no nível aprovar, limites no autônomo).
- Após executar, a conta foi lida de volta e o antes e o depois foram registrados.
