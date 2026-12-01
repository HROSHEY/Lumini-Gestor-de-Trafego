---
name: lumini-traducao-de-banners
description: Traduz e edita textos em banners e imagens de checkout renderizando um molde HTML limpo para garantir nitidez tipográfica. Use quando precisar alterar, traduzir ou refazer textos em banners, topos de checkout ou artes gráficas similares.
---

# Tradução e edição de banners

## Procedimento

1. **Localizar ou criar o molde HTML**
   - Procure no workspace o arquivo HTML original usado para gerar o banner. Se não existir, reconstrua o layout em HTML/CSS reproduzindo cores, ícones, fontes, espaçamentos e proporções da arte de referência.
   - **Regra:** nunca edite, apague com pincel/inpainting nem sobreponha texto diretamente sobre uma imagem rasterizada pronta (PNG/JPG), pois isso deixa resíduos e deixa as palavras borradas.

2. **Atualizar o texto e ajustar o layout**
   - Edite o texto diretamente no código HTML aplicando a tradução ou alteração solicitada (revisando ortografia e acentuação do idioma de destino).
   - Ajuste tamanhos de fonte, quebras de linha e espaçamentos no CSS caso o novo idioma mude o comprimento das frases, evitando cortes ou sobreposições.
   - Salve o molde HTML atualizado junto aos ativos do projeto para facilitar edições futuras.

3. **Renderizar o banner nas dimensões exatas**
   - Renderize o HTML em um navegador headless configurando o viewport para as dimensões exatas exigidas pela plataforma de destino (ex.: `1200x360` pixels para topo de checkout) e exporte em PNG sem compressão com perda.
   - **Regra:** exporte sempre em PNG na resolução nativa ou superior (`deviceScaleFactor` adequado), pois capturas fora da escala ou em JPG degradam a nitidez das letras.

4. **Inspecionar visualmente o arquivo gerado**
   - Abra e leia a imagem PNG gerada usando a ferramenta de leitura de imagem antes de responder ao usuário.
   - **Regra:** nunca entregue o banner sem inspecionar visualmente cada palavra renderizada, pois falhas de carregamento de fonte, cortes de caixa ou baixa resolução passam despercebidas apenas olhando o código.

## Formato de entrega e verificação

### Como verificar antes de entregar

- **Nitidez:** todas as palavras, selos, números e ícones estão perfeitamente legíveis, com bordas limpas e sem artefatos de borrão.
- **Fidelidade e idioma:** o texto está completo, sem erros de digitação ou mistura involuntária de idiomas, respeitando o alinhamento visual original.
- **Dimensões:** a resolução em pixels do PNG corresponde exatamente ao padrão da plataforma onde o banner será publicado.

### Como entregar ao usuário

- Entregue o link clicável do arquivo PNG final pronto para uso e o link do molde HTML salvo.
- Informe de forma direta as dimensões geradas e confirme os termos corrigidos/traduzidos.
- Não suba nem altere configurações em plataformas externas (como checkouts ou gerenciadores) sem pedido explícito do usuário; ofereça realizar o upload como próximo passo opcional.
