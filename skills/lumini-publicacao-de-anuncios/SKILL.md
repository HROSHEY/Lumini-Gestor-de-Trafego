---
name: lumini-publicacao-de-anuncios
description: Cria e publica anúncios na Meta (mídia, criativo e anúncio) a partir de arte e copy prontas, sempre criando pausado, conferindo tudo e ativando conforme o nível de autonomia da configuração (com a sua aprovação ou sozinho, dentro de limites). Use quando a pessoa pedir "sobe esse anúncio", "publica", "põe no ar", "cria a campanha com esses criativos", ou quando a rotina tiver criativos novos para publicar.
---

# Publicação de anúncios

Esta skill **leva o material pronto para dentro da Meta**: envia a imagem, cria o criativo e o anúncio, confere e ativa. Quem decide **quando o agente age sozinho** é o `nivel_de_autonomia` da configuração.

Recursos ao lado deste arquivo: `scripts/preparar.py` e `referencias/checklist-e-relatorio.md`.
Para criar arte e copy, use `lumini-variacoes-de-anuncio`. Para ler resultados, `lumini-metricas-meta-ads`. Para decidir o que pausar ou escalar, `lumini-otimizacao-de-campanhas`.

## Níveis de autonomia (da configuração)

| Nível | O que o agente faz nesta skill |
|---|---|
| **analista** | não publica nada: entrega o material e o passo a passo para você subir |
| **aprovar** (padrão) | cria tudo **pausado**, mostra o resumo e **espera o seu "pode ativar"** |
| **autonomo** | cria, confere e **ativa sozinho**, dentro dos limites da configuração, e relata depois |

**Condições do nível autônomo.** Só vale se: o `interruptor` está `ligado`; **todos os limites** da seção "Autonomia" estão preenchidos; e a ação está marcada como permitida (`pode_publicar_anuncios_novos`, `pode_ativar_anuncios_novos`, `pode_criar_campanhas`). Se faltar qualquer coisa, trate como **aprovar** e avise o que falta.

## Pré-requisitos

- **MCP de anúncios da Meta** conectado, com token de gestão (`ads_read` e `ads_management`).
- **Material pronto:** arte nas dimensões do formato, copy (texto principal, título, descrição e CTA), página de destino e nomes.
- **Configuração:** conta, pixel, página do Facebook, padrão de nomes e limites.

## Procedimento

1. **Ler a configuração.** Se o `interruptor` estiver `desligado` ou o nível for `analista`, **não publique**: entregue o material.
2. **Conferir os limites do dia.** Leia o histórico de atividades da conta (o MCP oferece) e conte os anúncios criados e as mudanças feitas hoje. Se atingiu `maximo_de_anuncios_novos_por_dia` ou `maximo_de_mudancas_por_dia`, **pare e relate**. Fora do `horario_de_trabalho`, só prepare, não publique.
3. **Conferir cada anúncio com o script.** Ele confere as dimensões da imagem, se a página de destino abre e monta o link com UTM (o nome do anúncio vai em `utm_content`, para cruzar com a plataforma de vendas):

   ```bash
   python3 -I scripts/preparar.py --imagem arte.png --formato 4x5 --url https://exemplo.com/oferta \
     --campanha BR_VENDAS_OFERTA-A_01-12 --anuncio AD02_IMG_GANCHO-DINHEIRO_V1
   ```

   Se sair com código 2 (`"ok": false`), **não publique**: corrija ou relate o motivo.
4. **Conferir preço e promessa.** O preço da arte é igual ao **preço final do checkout**, e a promessa da copy é igual à da página. Se não for, não publique.
5. **Evitar duplicados.** Leia os anúncios existentes e **não crie** outro com o mesmo nome ou a mesma arte e copy. Duplicar sem necessidade confunde a medição e pode gerar bloqueio.
6. **Escolher onde colocar.**
   - Prefira um **novo anúncio dentro de um conjunto existente**, ou **duplicar o conjunto do campeão**, para herdar público e orçamento.
   - **Campanha nova** só se `pode_criar_campanhas: sim` ou se a pessoa pediu.
   - **Nunca edite o campeão.**
7. **Criar, nesta ordem, com o MCP:** enviar a mídia → criar o criativo (página, texto principal, título, descrição, CTA e o link com UTM) → criar o anúncio com status **PAUSADO**, com os nomes padronizados da configuração.
8. **Ler de volta e conferir:** nome, status pausado, conjunto, link e UTM, texto idêntico ao entregue, imagem certa. Veja o preview, se o MCP oferecer, e o status de revisão da Meta.
9. **Ativar**, conforme o nível:
   - **aprovar:** mostre o resumo (tabela abaixo) e espere o "pode ativar".
   - **autonomo:** ative **somente se** (a) todas as conferências passaram, (b) o orçamento diário está dentro de `orcamento_maximo_por_anuncio_novo_por_dia`, (c) o total ativo do dia está dentro de `teto_de_gasto_diario_total`, (d) está no horário de trabalho e (e) a medição não tem duplicidade sem resolver. Se algo falhar, **deixe pausado** e diga o motivo.
10. **Depois de ativar:** leia a conta de volta para confirmar que está ativo, registre ([checklist e relatório](referencias/checklist-e-relatorio.md)) e combine a leitura dos resultados em 24 a 48 horas.
11. **Se a Meta reprovar:** leia o motivo, corrija **uma vez** o que for claramente o problema (texto ou arte) e reenvie. Se reprovar de novo, **pause e relate**. **Nunca tente contornar a revisão da Meta**: não troque palavras só para driblar o filtro, não disfarce o conteúdo e não crie contas ou páginas novas.

## Paradas obrigatórias (nível autônomo)

**Pare tudo e relate** se acontecer qualquer um destes:

- o gasto do dia chegou a `teto_de_gasto_diario_total`;
- a conta ou a página recebeu restrição ou aviso;
- duas reprovações seguidas;
- o custo por venda ficou acima do teto por `parar_se_custo_por_venda_acima_do_teto_por_dias` dias seguidos;
- o MCP deu erro 3 vezes seguidas;
- a ação pedida não está na lista de permitidas;
- os dados estão inconsistentes (preço diferente, página que não abre, imagem errada).

## O que nunca fazer (em qualquer nível)

- publicar sem conferir o material nem ativar sem ler de volta;
- editar, pausar ou apagar o campeão, ou qualquer item de `nunca_mexer_em`;
- **apagar** qualquer coisa (só pausar, e só se a configuração permitir);
- mudar público, objetivo ou orçamento fora do que a configuração permite;
- criar conversões, públicos ou pixels novos por conta própria;
- ultrapassar os limites ou "compensar" um limite atingido criando em outra campanha ou conta;
- publicar promessa que a página não sustenta;
- usar imagem, pessoa ou marca de terceiros.

## Formato do resumo e do relatório

| # | Anúncio | Onde ficou | Orçamento/dia | Status | Conferências | Observação |
|---|---|---|---|---|---|---|

Depois da tabela: **limites usados hoje** (anúncios novos, mudanças, gasto), **o que ficou pausado e por quê** e **os próximos passos**. No nível aprovar, termine com **"Posso ativar o anúncio 1?"**.

## Verificação antes de entregar

- O script `preparar.py` saiu com código 0 para cada anúncio.
- O preço e a promessa batem com a página e o checkout.
- Nenhum duplicado foi criado e o campeão não foi tocado.
- O status final foi lido de volta e confere com o relatado.
- Os limites do dia foram respeitados e informados.
- Nada foi ativado fora do que o nível de autonomia permite.
