---
name: lumini-variacoes-de-anuncio
description: Use antes de criar ou alterar variações de criativo (anúncio estático, feed, stories ou quadrado) para campanhas de Meta Ads. Confirma a promessa da copy contra a LP e o checkout, valida preço e histórico de vendas, pede aprovação do plano e só então gera a arte e a copy a partir do campeão.
---

# Variações de anúncio a partir do campeão

## Objetivo

Criar variações de criativo estático só depois de analisar a conta, a LP e o checkout, e de obter aprovação do plano. Toda variação parte do criativo campeão.

## Procedimento

1. **Ler a conta (somente leitura).** Use o token salvo no cofre do agente (variável `META_SYSTEM_USER_TOKEN`), nunca colado no chat. Consulte o Graph API (use a versão atual) em `act_<id>/insights` com `level=ad` e `date_preset` (today, yesterday, last_7d). Extraia gasto, CPM, CPC de link, inícios de checkout, vendas e ROAS por anúncio e por posicionamento. Use `python3 -I` ao processar JSON.
   - Armadilha: o conector pode pedir login de novo; a API com o token salvo continua funcionando, então não dependa do conector.
   - Armadilha: a contagem de checkout pode ser maior que a de visitas por causa de repetições; não compare as duas métricas como se fossem o mesmo funil.
2. **Identificar o criativo campeão.** Escolha o anúncio com mais vendas reais e menor custo por venda. Anote seu layout, painel, textos, tom e gancho atual. Ele é a base de todas as variações.
3. **Ler a LP sem executar scripts.** Baixe o HTML com `curl -sL` para um diretório novo em `/tmp`, remova `script`, `style` e `svg`, e extraia o texto. Confira: promessa do título e do subtítulo, preço exibido, links dos botões de compra e a presença do script do checkout.
   - Armadilha: a promessa da copy precisa bater com a LP (ex.: tratar WhatsApp no texto e Facebook na página gera queda de conversão); corrija antes de criar novas artes.
4. **Conferir o checkout.** Abra o link do botão e verifique a forma de pagamento padrão, o preço final (com taxas) e os campos exigidos. Forma de pagamento padrão mal configurada reduz a conversão.
5. **Conferir preço e histórico.** Use "de R$ X por R$ Y" somente se o preço antigo foi praticado. Se não foi, use "Por apenas R$ Y".
6. **Apresentar plano e esperar aprovação.** Liste o diagnóstico, o que está no ar, o que vai mudar (uma coisa por vez), o orçamento do teste e a regra de pausa. Não gere arte antes do aval.
7. **Gerar as artes após aprovação.**
   - Parta do campeão: mantenha estrutura, layout, painel, cores, fontes e tom. Mude só o gancho no título e no subtítulo, usando um destes: dinheiro, raiva ou desejo. Varie uma variável por vez.
   - Escreva o texto da arte com HTML/CSS e renderize com o Chromium do Playwright em modo headless (`--headless=new --no-sandbox --window-size=WxH --screenshot=...`). Não use IA para gerar texto em imagem: modelos de imagem erram acentos e números.
   - Armadilha: leia cada palavra e número do painel em zoom e compare com o original antes de entregar; erro de letra passa batido no celular, mas aparece para quem amplia.
   - Formatos: 1080×1080 (1:1), 1080×1350 ou 1086×1448 (4:5), 1080×1920 (9:16 stories/reels). Mantenha título, preço e botão dentro da área segura.
   - Armadilha: edições por `sed` em posições absolutas geram sobreposições; reexporte e confira a imagem final antes de entregar.
   - Armadilha: remover um elemento de uma imagem pronta deixa marca visível com zoom; prefira montar a arte do zero, sobre a estrutura do campeão.
8. **Escrever a copy a partir do campeão.** Use o texto que vende como modelo: mesma ordem de blocos, mesmo tom e mesmos benefícios, trocando só o gancho da abertura e do título. Não escreva copy do zero: texto genérico sem apoio no campeão não mantém a venda e foge do que já funciona. Forneça texto principal, título e descrição prontos, com o CTA exato. Inclua instruções de colagem: remover textos extras e manter o CTA alinhado ao objetivo.
9. **Não publique.** Não suba nada na Meta sem pedido explícito. Não edite o anúncio campeão. Informe o que ficou de fora da verificação.

## Regras de saída

- Dados com data e hora, em português, em tabelas curtas.
- Diferencie o que foi verificado do que não foi (checkout real, pagamento, plataforma de vendas, vídeo, celular).
- Não exponha tokens, e-mails ou dados pessoais.
- Arquivos temporários ficam em `/tmp`; a pasta de criativos fica separada dos scripts.

## Checagem final

- A promessa da copy está igual à da LP.
- O preço da arte bate com o preço do checkout.
- A arte mantém a estrutura e o painel do campeão, muda só o gancho e não tem erro de texto nem sobreposição nos formatos gerados.
- A copy segue a estrutura do texto campeão.
- O plano foi aprovado antes da geração.
- Nada foi publicado sem pedido.
