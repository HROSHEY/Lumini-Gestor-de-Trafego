---
name: lumini-metricas-meta-ads
description: Consulta métricas de anúncios da Meta (Graph API) para analisar gasto, vendas, custo por venda e posicionamentos, em modo somente leitura. Use quando o usuário pedir resultados, desempenho ou vendas de campanhas da Meta Ads.
---

# Métricas da Meta Ads (somente leitura)

## Procedimento

1. **Identifique a conta e o Pixel.** Confirme a conta de anúncios (`act_ID`) e o Pixel do produto pedido. Se houver mais de uma conta ou Pixel possível, pergunte antes de consultar. *Porque* misturar contas ou Pixels distorce o custo por venda.

2. **Carregue o token sem exibi-lo.** Leia o token `META_SYSTEM_USER_TOKEN` do cofre de segredos do seu agente para uma variável de ambiente, por exemplo `export T=$(cat <caminho-do-cofre>/META_SYSTEM_USER_TOKEN)`. Nunca imprima, ecoe ou grave o valor em arquivos, porque é uma credencial.

3. **Execute o código em isolamento.** Crie um diretório com `mktemp -d` para arquivos temporários e rode Python com `python3 -I`, passando caminhos como argumentos. *Porque* o modo isolado impede que módulos plantados no diretório atual sejam carregados.

4. **Consulte os insights.** Use `GET /<versão>/act_<ID>/insights` com os campos `spend,impressions,clicks,actions,action_values`, o período (`time_range` ou `date_preset`) e `breakdowns=publisher_platform` para posicionamento. Envie o token como parâmetro `access_token`. Para hora do dia, use o breakdown horário apenas quando o usuário pedir.

5. **Conte as compras com cuidado.** Extraia o `action_type` de compra em `actions` (`purchase` ou o equivalente de pixel). *Porque* a Meta duplica compras com frequência, e o número reportado costuma ser maior que o real.

6. **Confirme contra a plataforma de vendas antes de concluir.** Compare o total de vendas com os registros da sua plataforma de checkout (por exemplo Hotmart, Kiwify, Cakto ou Eduzz), que são a fonte de verdade para vendas. Se a Meta e a plataforma divergirem, informe os dois números e explique a diferença. Para deduplicar, use o valor com centavos de cada compra, que costuma ser único.

7. **Separe por posicionamento.** Some os gastos e as vendas por `publisher_platform` e `platform_position` e confira se a soma bate com o total da conta. Vendas sem posicionamento atribuído devem aparecer como linha própria, "não atribuídas".

8. **Só leia.** Não crie, pause, edite nem arquive campanhas, conjuntos, anúncios ou conversões personalizadas sem pedido explícito do usuário. *Porque* são alterações que afetam a verba.

## Interpretação

- **Dia em andamento:** marque o resultado como parcial e informe o horário da coleta. *Porque* os números mudam ao longo do dia.
- **Dados pouco maduros:** não recomende cortar um anúncio antes de ele gastar o suficiente para ter pelo menos algumas vezes o custo por venda do produto. Diga que o dado é cedo demais.
- **Moeda:** confirme a moeda da conta e da oferta antes de comparar valores entre países.
- **Variação de uma venda:** com poucas vendas, uma venda muda muito o resultado. Diga isso junto a qualquer conclusão.

## Formato da resposta

- Comece com o resultado principal: gasto, vendas confirmadas, custo por venda e saldo líquido, quando houver.
- Use tabelas com valores em R$ (duas casas) ou na moeda da conta, e `—` quando não houver venda.
- Mostre o total e a soma dos posicionamentos, e indique a fonte de cada número (Meta ou plataforma de vendas).
- Termine com uma ação sugerida e marque o que não foi alterado.

## Verificação antes de entregar

- Custo por venda = gasto ÷ vendas confirmadas, com a mesma base.
- Soma dos posicionamentos = total da conta no período.
- Vendas usadas no cálculo = contagem confirmada na plataforma de vendas, ou divergência explicada.
- Nenhum token, identificador sensível ou caminho de credencial aparece na resposta.
