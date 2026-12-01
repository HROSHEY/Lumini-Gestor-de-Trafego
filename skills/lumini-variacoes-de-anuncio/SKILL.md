---
name: lumini-variacoes-de-anuncio
description: Cria variações de criativo (arte e copy) a partir do anúncio campeão, para feed, quadrado, 4:5 e stories/reels, sempre depois de conferir conta, página e checkout e de o plano ser aprovado por você (ou seguir os limites do modo autônomo). Use quando a pessoa pedir "cria uma variação", "novos criativos", "refaz essa arte", "copy para esse anúncio", "preciso de escala com criativos" ou "gera a imagem do anúncio".
---

# Variações de anúncio a partir do campeão

Toda variação parte do criativo que **já vende**. No nível **aprovar**, nada é gerado antes de o plano ser aprovado. No nível **autônomo**, o plano é registrado e segue dentro dos limites da configuração. **Publicar** é com a skill `lumini-publicacao-de-anuncios`.

## Antes de começar

1. **Leia a configuração da conta** (`lumini-config.md`): conta, plataforma de vendas, preço final, cores e fonte da marca, padrão de nomes e como gerar imagens.
2. Os recursos desta skill ficam ao lado deste arquivo: `scripts/render.py`, `assets/criativo.html`, `referencias/ganchos.md`, `referencias/plano-de-teste.md` e `referencias/imagem-base.md`.

## Procedimento

1. **Ler a conta (somente leitura).** Use a skill `lumini-metricas-meta-ads` (`scripts/insights.py`) com `--nivel ad` e `--quebra posicionamento`, nos períodos hoje, ontem e últimos 7 dias. Extraia gasto, CPM, CPC de link, inícios de checkout, vendas e ROAS por anúncio e por posicionamento. Confirme as vendas na plataforma de checkout.
   - Armadilha: o conector pode pedir login de novo; a API com o token salvo continua funcionando, então não dependa do conector.
   - Armadilha: a contagem de checkout pode ser maior que a de visitas por causa de repetições; não compare as duas como se fossem o mesmo funil.
2. **Identificar o campeão.** O anúncio com mais vendas reais e menor custo por venda. Anote layout, painel, textos, tom e gancho. Ele é a base de todas as variações.
3. **Ler a página sem executar scripts.** Baixe o HTML com `curl -sL` para um diretório novo em `/tmp`, remova `script`, `style` e `svg` e extraia o texto. Confira a promessa do título e do subtítulo, o preço, os links dos botões e a presença do script do checkout.
   - Armadilha: a promessa da copy precisa bater com a página (por exemplo, falar de WhatsApp no texto e de Facebook na página derruba a conversão). Corrija antes de criar artes novas.
4. **Conferir o checkout.** Abra o link do botão e verifique forma de pagamento padrão, **preço final com taxas** e campos exigidos. Alguns checkouts somam uma taxa ao valor exibido: a arte deve mostrar o que o cliente paga.
5. **Conferir preço e histórico.** Use "de R$ X por R$ Y" somente se o preço antigo foi praticado. Se não, "Por apenas R$ Y".
6. **Apresentar o plano.** Use o modelo de `referencias/plano-de-teste.md`: diagnóstico, o que está no ar, **uma** mudança, hipótese, métrica, orçamento do teste e regra de pausa. No nível **aprovar**, espere o aval antes de gerar arte. No **autônomo**, registre o plano e siga, respeitando `maximo_de_anuncios_novos_por_dia`.
7. **Gerar a imagem de base (opcional).** Se a configuração indicar o Gemini (assinatura conectada ou API), peça a ele a **imagem de fundo**, seguindo `referencias/imagem-base.md`: sem texto, com espaço livre para o título e nas proporções certas. Guarde a chave da API no cofre, nunca no chat.
8. **Montar a arte em HTML e renderizar.** Parta do campeão: mantenha estrutura, painel, cores, fontes e tom, e mude só o gancho do título e do subtítulo (veja `referencias/ganchos.md`). Uma variável por vez.

   ```bash
   python3 -I scripts/render.py --html assets/criativo.html --formato 4x5 --saida criativos/ad02_v1_4x5.png \
     --var TITULO="..." --var SUBTITULO="..." --var PRECO="..." --var CTA="..." --var IMAGEM=base.png
   ```

   Formatos prontos: `1x1` (1080×1080), `4x5` (1080×1350), `4x5-alta` (1086×1448) e `9x16` (1080×1920, stories e reels). Marcadores, cores e fonte: veja o comentário no topo do modelo. O script confere as dimensões do PNG ao final.
   - **Não use IA para gerar o texto da imagem.** Modelos de imagem erram acentos e números. O texto entra pelo HTML.
   - Armadilha: leia cada palavra e número em zoom e compare com o original antes de entregar.
   - Armadilha: confira a arte no tamanho de um celular. O 9x16 já reserva 250 px livres no topo e 340 px embaixo; mantenha título, preço e botão dentro da área segura.
   - Armadilha: remover um elemento de uma imagem pronta deixa marca com zoom. Monte a arte do zero.
9. **Escrever a copy a partir do campeão.** Use o texto que vende como modelo: mesma ordem de blocos, mesmo tom e mesmos benefícios, trocando só o gancho da abertura e do título. Não escreva do zero. Entregue **texto principal, título e descrição prontos**, com o CTA exato e instruções de colagem (remover textos extras e manter o CTA alinhado ao objetivo).
10. **Dar nomes padronizados** a campanha, conjunto e anúncio, seguindo o padrão da configuração. Assim dá para identificar cada variação no relatório.
11. **Entregue ou publique conforme o nível.** Publicar é com a skill `lumini-publicacao-de-anuncios`. No nível analista, ou sem essa skill, entregue o material e não suba nada. Em qualquer nível, não edite o campeão e informe o que ficou de fora da verificação.

## Regras de saída

- Dados com data e hora, em português, em tabelas curtas.
- Diferencie o que foi verificado do que não foi (checkout real, pagamento, plataforma de vendas, vídeo, celular).
- Não exponha tokens, e-mails ou dados pessoais.
- Arquivos temporários em `/tmp`; a pasta de criativos fica separada dos scripts.

## Checagem final

- A promessa da copy é igual à da página.
- O preço da arte é igual ao preço final do checkout.
- A arte mantém a estrutura do campeão, muda só o gancho, não tem erro de texto nem sobreposição e cabe na área segura.
- As dimensões do PNG são as do formato pedido.
- A copy segue a estrutura do texto campeão.
- O plano foi aprovado (nível aprovar) ou registrado dentro dos limites (autônomo), e nada foi publicado fora do que o nível permite.
